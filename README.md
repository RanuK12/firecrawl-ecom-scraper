# Firecrawl E-commerce Scraper

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![Firecrawl](https://img.shields.io/badge/Firecrawl-v4.30.2%2B-green.svg)](https://firecrawl.dev)
[![Demo Mode](https://img.shields.io/badge/Demo%20Mode-Ready-brightgreen.svg)](https://github.com/RanuK12/firecrawl-ecom-scraper#modo-demo-sin-api-key)

Un scraper de e-commerce profesional que extrae catálogos de productos, precios e información de stock usando la API de Firecrawl. Ideal para análisis de mercado, comparación de precios y monitoreo de inventario.

## Inicio rápido (2 minutos)

Probá el scraper en 2 minutos sin registrarte en Firecrawl:

```bash
git clone https://github.com/RanuK12/firecrawl-ecom-scraper.git
cd firecrawl-ecom-scraper
pip install -r requirements.txt
python3 -m scraper --demo --output output.csv
```

Verás `output.csv` generado con datos de muestra. El formato es el mismo que [`sample_output.csv`](sample_output.csv).

## Quick Start

Prueba el scraper en 2 minutos sin registrarte en Firecrawl:

1. Copia el archivo de entorno de ejemplo:
```bash
cp .env.example .env
```

2. Ejecuta el scraper en modo demo (sin API key):
```bash
python3 -m scraper --demo --output output.csv
```

3. Verás `output.csv` generado en la carpeta del proyecto con los datos de muestra. Puedes ver el formato esperado en [`sample_output.csv`](sample_output.csv).

---

## Características

- 🚀 Extracción rápida de datos de productos mediante API Firecrawl
- 💰 Manejo automático de múltiples formatos de precios (€, $, € con comas decimales)
- 📊 Exportación a CSV con estructura limpia y organizada
- 🔒 Manejo robusto de errores con reintentos automáticos
- 🎯 Soporte para sitios de prueba y producción
- 💻 Interfaz de línea de comandos intuitiva
- 🎨 Salida en terminal con formato agradable (opcional)

## Instalación

1. Clona este repositorio:
```bash
git clone https://github.com/RanuK12/firecrawl-ecom-scraper.git
cd firecrawl-ecom-scraper
```

2. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## Configuración

1. Obtén tu clave API de Firecrawl:
   - Visita [https://firecrawl.dev](https://firecrawl.dev)
   - Regístrate y obtén tu clave API gratuita

2. Crea un archivo `.env` en la raíz del proyecto:
```bash
cp .env.example .env
```

3. Edita el archivo `.env` con tus datos:
```env
FIRECRAWL_API_KEY=sk-tu_clave_aqui
TARGET_URL=https://webscraper.io/test-sites/e-commerce/static
OUTPUT_CSV=output.csv
```

## Uso

### Ejemplo Básico

Ejecuta el scraper en un sitio de prueba:
```bash
python3 -m scraper
```

### Ejemplo con Parámetros Personalizados

Scrapea un sitio específico con salida personalizada:
```bash
python3 -m scraper --url https://example.com/products --output custom_products.csv --no-rich
```

### Modo Demo (¡Sin API Key!)

**¡NUEVO!** Prueba el scraper completo en 2 minutos sin registrarte en Firecrawl:
```bash
python example_run.py
```
El modo demo usa datos de muestra locales y genera el mismo CSV de salida que el modo real. Ideal para evaluar el producto antes de comprar.

### Ejemplo con Script de Demostración

Usa el script de ejemplo para probar rápidamente:
```bash
python example_run.py
```

## Formato de Salida CSV

El scraper genera un archivo CSV con la siguiente estructura:

| name | price | stock | description |
|------|-------|-------|-------------|
| Sample Shirt | 19.99 | 100 | A comfortable cotton shirt |
| Sample Shoes | 49.99 | 50 | Durable running shoes |

**Columnas:**
- `name`: Nombre del producto
- `price`: Precio formateado (sin símbolos de moneda)
- `stock`: Cantidad disponible en inventario
- `description`: Descripción corta del producto

## Validar el CSV de salida

Antes de entregar o usar el CSV generado, valida que cumple el esquema esperado (name, price, stock, description) y que no tiene celdas vacías ni precios mal formateados:

```bash
python validate_output.py output.csv
```

Devuelve código de salida `0` si todo está bien, `1` si hay errores, imprimiendo un resumen de cada problema encontrado. Úsalo en tu pipeline de CI o antes de enviar el archivo a un cliente.

## Requisitos

- Python 3.8+
- Clave API de Firecrawl (gratis disponible)

## Contribuciones

Las contribuciones son bienvenidas. Por favor, abre un issue o envía un pull request.

## Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo LICENSE para más detalles.

## Autor

[RanuK12](https://github.com/RanuK12)