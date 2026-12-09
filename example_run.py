#!/usr/bin/env python3
"""Ejemplo de uso del Firecrawl E-commerce Scraper.

Genera un CSV de muestra con productos de ejemplo y lo valida contra el
esquema esperado. No requiere clave de API de Firecrawl: usa datos
hardcodeados para que cualquier comprador vea el resultado antes de instalar.

Uso:
    python example_run.py

Salida:
    output.csv  (CSV válido listo para usar)
"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from validate_output import validate

OUTPUT_CSV = Path(__file__).resolve().parent / "output.csv"

SAMPLE_PRODUCTS = [
    {
        "name": "Sample Shirt",
        "price": "19.99",
        "stock": "100",
        "description": "A comfortable cotton shirt",
    },
    {
        "name": "Sample Shoes",
        "price": "49.99",
        "stock": "50",
        "description": "Durable running shoes",
    },
    {
        "name": "Wireless Headphones",
        "price": "89.50",
        "stock": "30",
        "description": "Noise-cancelling over-ear headphones",
    },
    {
        "name": "Stainless Steel Water Bottle",
        "price": "24.90",
        "stock": "75",
        "description": "500ml insulated bottle",
    },
    {
        "name": "Mechanical Keyboard",
        "price": "69.99",
        "stock": "20",
        "description": "Compact 60% keyboard with blue switches",
    },
]

HEADERS = ["name", "price", "stock", "description"]


def main() -> None:
    OUTPUT_CSV.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_CSV.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=HEADERS)
        writer.writeheader()
        writer.writerows(SAMPLE_PRODUCTS)

    print(f"✅ Generado {OUTPUT_CSV} con {len(SAMPLE_PRODUCTS)} productos de ejemplo.")

    ok = validate(str(OUTPUT_CSV))
    if ok:
        print("✅ CSV válido: esquema correcto y sin errores.")
    else:
        print("❌ El CSV generado no pasó la validación.")
        sys.exit(1)


if __name__ == "__main__":
    main()
