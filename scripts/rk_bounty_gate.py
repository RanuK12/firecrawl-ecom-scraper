#!/usr/bin/env python3
"""Portón de calidad antes de abrir PR en firecrawl-ecom-scraper."""
import json
import subprocess
import sys
import os


def revisar(ctx):
    changes = ctx.get("changes", {})
    added = changes.get("added_files", [])
    modified = changes.get("modified_files", [])

    # 1. El validador existe
    if "validate_output.py" not in added and not os.path.exists("validate_output.py"):
        print("ERROR: validate_output.py no existe.")
        sys.exit(1)

    # 2. El validador ejecuta y pasa contra demo_output.csv
    try:
        r = subprocess.run(
            ["python3", "validate_output.py", "demo_output.csv"],
            capture_output=True, text=True,
        )
        if r.returncode != 0:
            print(f"ERROR: validate_output.py falló contra demo_output.csv:\n{r.stdout}{r.stderr}")
            sys.exit(1)
    except Exception as exc:
        print(f"ERROR: no se pudo ejecutar validate_output.py: {exc}")
        sys.exit(1)

    # 3. README ya no referencia sample_output.csv inexistente
    if os.path.exists("README.md"):
        readme = open("README.md", encoding="utf-8").read()
        if "sample_output.csv" in readme:
            print("ERROR: README aún referencia sample_output.csv inexistente.")
            sys.exit(1)

    # 4. Repo actualizado respecto a origin/main
    try:
        subprocess.run(["git", "fetch", "origin"], check=True, capture_output=True)
        subprocess.run(["git", "merge", "--ff-only", "origin/main"], check=True, capture_output=True)
    except subprocess.CalledProcessError as exc:
        print(f"ERROR: El repositorio no está actualizado: {exc}")
        sys.exit(1)

    print("Portón revisado con éxito.")
    sys.exit(0)


if __name__ == "__main__":
    ctx = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    revisar(ctx)
