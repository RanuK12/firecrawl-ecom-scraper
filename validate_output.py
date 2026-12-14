#!/usr/bin/env python3
"""Valida el CSV de salida del Firecrawl E-commerce Scraper.

Comprueba que el archivo cumple el esquema esperado
(name, price, stock, description), que no tiene celdas vacías ni
precios mal formateados.

Uso:
    python validate_output.py <archivo.csv>

Devuelve código de salida 0 si todo está bien, 1 si hay errores.
"""

import csv
import re
import sys

REQUIRED_COLUMNS = ["name", "price", "stock", "description"]
PRICE_RE = re.compile(r"^-?\d+(\.\d{1,2})?$")


def validate(path: str) -> int:
    errors = []

    try:
        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames is None:
                print("❌ El archivo está vacío o no tiene encabezados.")
                return 1

            missing = [c for c in REQUIRED_COLUMNS if c not in reader.fieldnames]
            if missing:
                print(f"❌ Columnas faltantes: {', '.join(missing)}")
                return 1

            for i, row in enumerate(reader, start=2):
                for col in REQUIRED_COLUMNS:
                    value = (row.get(col) or "").strip()
                    if value == "":
                        errors.append(f"Fila {i}: celda vacía en '{col}'")
                        continue
                    if col == "price" and not PRICE_RE.match(value):
                        errors.append(f"Fila {i}: precio mal formateado '{value}' en '{col}'")
                    if col == "stock" and not value.isdigit():
                        errors.append(f"Fila {i}: stock no es un entero '{value}' en '{col}'")

    except FileNotFoundError:
        print(f"❌ No se encontró el archivo: {path}")
        return 1
    except csv.Error as exc:
        print(f"❌ Error leyendo el CSV: {exc}")
        return 1

    if errors:
        print(f"❌ Se encontraron {len(errors)} problema(s):")
        for err in errors[:20]:
            print(f"   - {err}")
        if len(errors) > 20:
            print(f"   ... y {len(errors) - 20} más")
        return 1

    print(f"✅ CSV válido: {path}")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(f"Uso: python {sys.argv[0]} <archivo.csv>")
        sys.exit(2)
    sys.exit(validate(sys.argv[1]))
