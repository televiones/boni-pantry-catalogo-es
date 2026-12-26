# Productos de España (Open Food Facts)

Lista derivada de la base de datos de [Open Food Facts](https://openfoodfacts.org) y sus colaboradores, usada por la app Boni Pantry para sugerir productos mientras se escribe.

`productos-es.tsv.gz`: 328.396 productos con nombre vendidos en España, según la exportación del 2026-12-26. Texto UTF-8 separado por tabuladores, sin cabecera: código de barras, nombre, marcas y cantidad. Los más escaneados van primero.

Cambios respecto al original: solo productos con `en:spain` en sus países, con nombre y código de 8 o de 12 a 14 cifras; solo esos cuatro campos; espacios y caracteres de control normalizados, textos recortados y correos, usuarios y enlaces quitados. No incluye fotos ni datos de personas usuarias de Boni Pantry.

## Licencia

Esta base de datos se ofrece bajo la [Open Database License (ODbL) 1.0](LICENSE.txt), igual que el original. Cada contenido individual está bajo la [Database Contents License 1.0](https://opendatacommons.org/licenses/dbcl/1-0/). Si la usas, cita a Open Food Facts y la licencia.

## Volver a generarla

```sh
curl -sSL https://static.openfoodfacts.org/data/en.openfoodfacts.org.products.csv.gz | gzip -dc | python3 build.py
```
