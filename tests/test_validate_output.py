"""Tests para validate_output.py — valida el esquema del CSV de salida del scraper."""

import csv
import os
import tempfile
import unittest

from validate_output import validate


def _write_csv(rows, header=("name", "price", "stock", "description")):
    """Escribe un CSV temporal y devuelve su path."""
    fd, path = tempfile.mkstemp(suffix=".csv")
    with os.fdopen(fd, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        for row in rows:
            writer.writerow(row)
    return path


class TestValidateOutput(unittest.TestCase):
    def test_csv_valido_pasa(self):
        """El CSV de muestra del repo debe pasar la validación."""
        path = "example_output.csv"
        self.assertTrue(os.path.exists(path), "example_output.csv debe existir")
        self.assertTrue(validate(path), "CSV válido debe pasar la validación")

    def test_columna_faltante_falla(self):
        """Un CSV sin la columna 'price' debe fallar la validación."""
        path = _write_csv([["Camisa", "100", "Una camisa bonita"]],
                          header=("name", "stock", "description"))
        try:
            self.assertFalse(validate(path), "CSV sin columna 'price' debe fallar")
        finally:
            os.remove(path)

    def test_fila_vacia_falla(self):
        """Un CSV con una fila vacía debe fallar la validación."""
        path = _write_csv([["", "", "", ""]])
        try:
            self.assertFalse(validate(path), "CSV con fila vacía debe fallar")
        finally:
            os.remove(path)


if __name__ == "__main__":
    unittest.main()
