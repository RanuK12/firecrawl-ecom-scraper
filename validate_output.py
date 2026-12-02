#!/usr/bin/env python3
"""Valida que un CSV de salida del scraper cumpla el esquema esperado.

Uso:
    python validate_output.py output.csv

Devuelve código de salida 0 si todo está bien, 1 si hay errores.
"""
import csv
import sys
from pathlib import Path

EXPECTED_HEADERS = ["name", "price", "stock", "description"]


def validate(path: str) -> bool:
    file = Path(path)
    if not file.exists():
        print(f"❌ El archivo no existe: {path}")
        return False

    errors = []
    try:
        with file.open(newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            headers = reader.fieldnames or []

            if headers != EXPECTED_HEADERS:
                errors.append(
                    f"Encabezados inválidos: {headers} (esperados {EXPECTED_HEADERS})"
                )

            for i, row in enumerate(reader, start=2):
                for col in EXPECTED_HEADERS:
                    if not row.get(col) or not str(row[col]).strip():
                        errors.append(f"Fila {i}: celda vacía en '{col}'")
                price = (row.get("price") or "").strip()
                if price and not price.replace(".", "", 1).isdigit():
                    errors.append(f"Fila {i}: precio mal formado '{price}'")
                stock = (row.get("stock") or "").strip()
                if stock and not stock.isdigit():
                    errors.append(f"Fila {i}: stock no numérico '{stock}'")
    except Exception as exc:  # noqa: BLE001
        print(f"❌ Error leyendo el CSV: {exc}")
        return False

    if errors:
        print(f"❌ {len(errores)} error(es) encontrado(s):") if False else None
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
