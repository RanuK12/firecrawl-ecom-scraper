"""Validador de CSV de salida del scraper de e-commerce.

Espera un CSV con columnas: name, price, stock, description.
"""

import csv
from pathlib import Path

EXPECTED_HEADERS = ["name", "price", "stock", "description"]


def validate_csv(path: str) -> list[str]:
    """Valida un CSV y devuelve una lista de errores (vacía si es válido)."""
    errors: list[str] = []

    file = Path(path)
    if not file.exists():
        errors.append(f"Archivo no encontrado: {path}")
        return errors

    try:
        with file.open(newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            headers = reader.fieldnames or []

            if headers != EXPECTED_HEADERS:
                errors.append(
                    f"Columnas faltantes o incorrectas: {headers} "
                    f"(esperadas {EXPECTED_HEADERS})"
                )
                return errors

            for i, row in enumerate(reader, start=2):
                for col in EXPECTED_HEADERS:
                    if not row.get(col) or not str(row[col]).strip():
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


def parse_price(price_str: str):
    """Devuelve el precio como float, o None si no es un precio válido.

    Soporta formatos europeos y con símbolo: "19,99", "1.200,50", "$1,200.50".
    """
    price_str = (price_str or "").strip()
    if not price_str:
        return None

    cleaned = price_str.replace("$", "").replace("€", "").replace(" ", "")

    # Formato europeo: "1.200,50" -> 1200.50 ; "19,99" -> 19.99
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


def validate(path: str) -> bool:
    """Imprime los errores y devuelve True si el CSV es válido."""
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
