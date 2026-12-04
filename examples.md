# Ejemplos de uso

El scraper tiene dos modos: **demo** (sin API key, datos de prueba) y **producción** (con tu clave de Firecrawl).

## 1. Demo rápido (2 minutos, sin instalar nada extra)

```bash
# Cloná el repo
git clone https://github.com/RanuK12/firecrawl-ecom-scraper.git
cd firecrawl-ecom-scraper

# Instalá dependencias
pip install -r requirements.txt

# Ejecutá en modo demo (usa datos de prueba, no necesita API key)
python3 -m scraper --demo --output productos_demo.csv
```

Esto genera `productos_demo.csv` con productos de ejemplo. Listo para ver el formato de salida antes de comprar/usar.

## 2. Producción (con tu clave de Firecrawl)

```bash
# Copiá el archivo de ejemplo de variables de entorno
cp .env.example .env
# Edité .env y pegá tu FIRECRAWL_API_KEY (gratis en https://firecrawl.dev)

# Ejecutá contra un sitio real
python3 -m scraper \
  --url https://webscraper.io/test-sites/e-commerce/static \
  --output productos.csv \
  --format csv
```

Opciones útiles:
- `--limit 50` → tope de productos a guardar
- `--format json` → salida en JSON
- `--pretty` → JSON con indentación
- `--no-rich` → salida en texto plano (útil en CI/cron)
- `--version` → muestra la versión

## 3. Salida de muestra

El repo incluye `sample_output.csv` con el formato exacto que produce el scraper:

| name | price | stock | description |
|------|-------|-------|-------------|
| Sample Shirt | 19.99 | 100 | A comfortable cotton shirt |
| Sample Shoes | 49.99 | 50 | Durable running shoes |
| ... | ... | ... | ... |

## 4. Script de demostración

También está `run_demo.sh` que hace todo automáticamente:

```bash
./run_demo.sh
```
