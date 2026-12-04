#!/usr/bin/env python3
"""Valida que un CSV de salida del scraper cumpla el esquema esperado.

Uso:
    python validate_output.py output.csv

Devuelve código de salida 0 si todo está bien, 1 si hay errores.
"""
import csv
import re
import sys
from pathlib import Path

EXPECTED_HEADERS = ["name", "price", "stock", "description"]


def parse_price(value: str):
    """Convierte un string de precio a float. Soporta 19.99, 19,99, 1.200,50 y $1,200.50."""
    if value is None:
        return None
    text = str(value).strip()
    if not text:
        return None
    text = text.replace("$", "").replace(" ", "")
    if "," in text and "." in text:
        # El separador decimal es el que aparece más cerca del final.
        # Ej: 1.200,50 (europeo) vs 1,200.50 (americano)
        last_dot = text.rfind(".")
        last_comma = text.rfind(",")
        if last_comma > last_dot:
            # Europeo: punto es miles, coma es decimal
            text = text.replace(".", "").replace(",", ".")
        else:
            # Americano: coma es miles, punto es decimal
            text = text.replace(",", "")
    elif "," in text:
        # 19,99 -> 19.99
        text = text.replace(",", ".")
    try:
        return float(text)
    except ValueError:
        return None


def validate_csv(path: str):
    """Devuelve lista de errores (vacía si es válido)."""
    file = Path(path)
    if not file.exists():
        return [f"Archivo no encontrado: {path}"]

    errors = []
    try:
        with file.open(newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            headers = reader.fieldnames or []

            if headers != EXPECTED_HEADERS:
                errors.append(
                    f"Columnas faltantes o inválidas: {headers} (esperadas {EXPECTED_HEADERS})"
                )

            for i, row in enumerate(reader, start=2):
                for col in EXPECTED_HEADERS:
                    if not row.get(col) or not str(row[col]).strip():
                        errors.append(f"Fila {i}: celda vacía en '{col}'")
                price = parse_price(row.get("price") or "")
                if price is None and (row.get("price") or "").strip():
                    errors.append(f"Fila {i}: precio inválido '{row.get('price')}'")
                stock = (row.get("stock") or "").strip()
                if stock and not stock.isdigit():
                    errors.append(f"Fila {i}: stock no es entero '{stock}'")
    except Exception as exc:  # noqa: BLE001
        return [f"Error leyendo el CSV: {exc}"]

    return errors


def validate(path: str) -> bool:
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
