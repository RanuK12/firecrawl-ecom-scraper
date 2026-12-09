#!/usr/bin/env python3
"""Valida que un CSV de salida del scraper cumpla el esquema esperado.

Uso:
    python validate_output.py output.csv

Devuelve código de salida 0 si todo está bien, 1 si hay errores.
"""
import csv
import sys
import re
from pathlib import Path

EXPECTED_HEADERS = ["name", "price", "stock", "description"]


def parse_price(price_str: str):
    """Convierte un string de precio a float.

    Soporta formatos: "19.99", "19,99", "1.200,50", "$1,200.50".
    Devuelve None si no se puede parsear.
    """
    if price_str is None:
        return None
    s = str(price_str).strip()
    if not s:
        return None
    # Quita símbolos de moneda y espacios
    s = re.sub(r"[^\d.,]", "", s)
    if not s:
        return None
    # Detecta decimal europeo (coma) vs americano (punto)
    if "," in s and "." in s:
        # Ambos: el último separador es el decimal
        if s.rfind(",") > s.rfind("."):
            # Europeo: 1.200,50 -> 1200.50
            s = s.replace(".", "").replace(",", ".")
        else:
            # Americano: 1,200.50 -> 1200.50
            s = s.replace(",", "")
    elif "," in s:
        # Solo coma: puede ser decimal europeo o miles
        parts = s.split(",")
        if len(parts[-1]) == 2:
            # Decimal europeo: 19,50 -> 19.50
            s = s.replace(",", ".")
        else:
            # Miles: 1,200 -> 1200
            s = s.replace(",", "")
    try:
        return float(s)
    except ValueError:
        return None


def validate_csv(path: str) -> list:
    """Valida un CSV y devuelve una lista de errores (vacía si está bien)."""
    file = Path(path)
    if not file.exists():
        return [f"Archivo no encontrado: {path}"]

    errors = []
    try:
        with file.open(newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            headers = reader.fieldnames or []

            missing = [h for h in EXPECTED_HEADERS if h not in headers]
            if missing:
                errors.append(
                    f"Columnas faltantes: {', '.join(missing)} (esperados {EXPECTED_HEADERS})"
                )

            for i, row in enumerate(reader, start=2):
                for col in EXPECTED_HEADERS:
                    if col not in headers or not row.get(col) or not str(row[col]).strip():
                        errors.append(f"Fila {i}: celda vacía en '{col}'")
                price = (row.get("price") or "").strip()
                if price and parse_price(price) is None:
                    errors.append(f"Fila {i}: precio inválido '{price}'")
                stock = (row.get("stock") or "").strip()
                if stock and not stock.isdigit():
                    errors.append(f"Fila {i}: stock no es entero '{stock}'")
    except Exception as exc:  # noqa: BLE001
        errors.append(f"Error leyendo el CSV: {exc}")

    return errors


def validate(path: str) -> bool:
    """Wrapper de compatibilidad: imprime errores y devuelve bool."""
    errors = validate_csv(path)
    if errors:
        print(f"❌ {len(errors)} error(es) encontrado(s):")
        for err in errors[:10]:
            print(f"   - {err}")
        if len(errors) > 10:
            print(f"   ... y {len(errors) - 10} más")
        return False
    print("✅ CSV válido: esquema correcto y sin errores.")
    return True


if __name__ == "__main__":
    ok = validate(sys.argv[1] if len(sys.argv) > 1 else "output.csv")
    sys.exit(0 if ok else 1)
