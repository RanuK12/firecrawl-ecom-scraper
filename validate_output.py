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


def parse_price(value: str):
    """Convierte un string de precio a float. Soporta 19.99, 19,99, 1.200,50 y $1,200.50."""
    if value is None:
        return None
    text = str(value).strip()
    if not text:
        return None
    cleaned = text.replace("$", "").replace(" ", "")
    # Formato europeo: 1.200,50 -> 1200.50
    if "," in cleaned and "." in cleaned:
        if cleaned.rfind(",") > cleaned.rfind("."):
            cleaned = cleaned.replace(".", "").replace(",", ".")
        else:
            cleaned = cleaned.replace(",", "")
    elif "," in cleaned:
        cleaned = cleaned.replace(",", ".")
    try:
        return float(cleaned)
    except ValueError:
        return None


def validate_csv(path: str):
    """Valida un CSV y devuelve lista de errores (vacía si es válido)."""
    errors = []
    file = Path(path)
    if not file.exists():
        return [f"Archivo no encontrado: {path}"]
    try:
        with file.open(newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            headers = reader.fieldnames or []
            missing = [c for c in EXPECTED_HEADERS if c not in headers]
            if missing:
                errors.append(f"Columnas faltantes: {missing}")
            for i, row in enumerate(reader, start=2):
                for col in EXPECTED_HEADERS:
                    if col not in row or not row.get(col) or not str(row[col]).strip():
                        errors.append(f"Fila {i}: celda vacía en '{col}'")
                        continue
                    if col == "price":
                        if parse_price(row[col]) is None:
                            errors.append(f"Fila {i}: precio inválido '{row[col]}'")
                    elif col == "stock":
                        try:
                            int(str(row[col]).strip())
                        except (ValueError, TypeError):
                            errors.append(f"Fila {i}: stock no es entero '{row[col]}'")
    except Exception as exc:
        return [f"Error leyendo el CSV: {exc}"]
    return errors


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
