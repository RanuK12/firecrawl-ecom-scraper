#!/usr/bin/env python3
"""Valida que un CSV de salida tenga las columnas esperadas del scraper.

Uso:
    python validate_output.py [archivo.csv]
"""

import csv
import sys
from pathlib import Path

EXPECTED_COLUMNS = ["name", "price", "stock", "description"]


def parse_price(price_str: str) -> float | None:
    """Convierte string de precio a float, soportando múltiples formatos.
    
    Ejemplos válidos:
        "19.99" → 19.99
        "19,99" → 19.99
        "1.200,50" → 1200.50
        "$1,200.50" → 1200.50
    
    Devuelve None si no es válido.
    """
    if not price_str or not isinstance(price_str, str):
        return None
    
    # Limpiar símbolos de moneda y espacios
    price_str = price_str.strip().replace("$", "").replace("€", "").replace("USD", "").replace("EUR", "")
    
    try:
        # Determinar cuál es el separador decimal (el último aparece en el string)
        last_comma = price_str.rfind(",")
        last_dot = price_str.rfind(".")
        
        if last_comma > last_dot:
            # Coma es decimal: "19,99" o "1.200,50" → quitar puntos (miles), cambiar coma por punto
            price_str = price_str.replace(".", "").replace(",", ".")
        elif last_dot > last_comma:
            # Punto es decimal: "19.99" o "1,200.50" → quitar comas (miles)
            price_str = price_str.replace(",", "")
        else:
            # No hay separadores o solo uno
            price_str = price_str.replace(",", ".")
        
        return float(price_str)
    except (ValueError, TypeError):
        return None


def validate_csv(path: str | Path) -> list[str]:
    """Valida un CSV de salida, retorna lista de errores (vacía si OK)."""
    errors = []
    csv_path = Path(path)
    
    # Verificar archivo existe
    if not csv_path.exists():
        errors.append(f"no encontrado: {csv_path}")
        return errors
    
    try:
        with csv_path.open(newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            
            # Verificar columnas
            missing = [c for c in EXPECTED_COLUMNS if c not in reader.fieldnames]
            if missing:
                errors.append(f"Columnas faltantes: {missing}")
            
            # Verificar filas
            for i, row in enumerate(reader, start=2):  # start=2 porque fila 1 es header
                # Verificar celdas vacías
                for col in EXPECTED_COLUMNS:
                    if not row.get(col):
                        errors.append(f"fila {i}: columna '{col}' vacía")
                
                # Verificar precio válido
                price_str = row.get("price", "")
                if not parse_price(price_str):
                    errors.append(f"fila {i}: precio inválido: '{price_str}'")
                
                # Verificar stock entero
                stock_str = row.get("stock", "")
                try:
                    if stock_str and not int(stock_str) >= 0:
                        errors.append(f"fila {i}: stock inválido: '{stock_str}'")
                except (ValueError, TypeError):
                    errors.append(f"fila {i}: stock no es entero: '{stock_str}'")
                    
    except Exception as e:
        errors.append(f"error al procesar CSV: {str(e)}")
    
    return errors


def main() -> int:
    csv_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("demo_output.csv")
    errors = validate_csv(csv_path)
    if errors:
        print(f"❌ {csv_path} tiene errores:")
        for err in errors:
            print(f"   • {err}")
        return 1
    print(f"✅ {csv_path} es válido")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
