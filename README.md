# Mangrovex v0.1.0

Familia tipográfica derivada de Montserrat Alternates. Diseño derivado de **Manuel Vega Ulloa**. Los créditos originales se conservan y el proyecto se distribuye bajo [SIL Open Font License 1.1](OFL.txt).

[Ver el espécimen en GitHub Pages](https://mangrovex.github.io/mangrovex-typeface/) para explorar las 18 variantes y copiar los dos símbolos.

## Estado

Mangrovex incluye nueve pesos y sus cursivas en TTF, OTF y WOFF2. La `N` amplía la forma de la `n` y las letras `e`, `v` y `x` proceden del original de cada estilo.

## Preparación

Requiere Python 3.10+, FontForge CLI y Homebrew en macOS:

```sh
brew install fontforge
python3 -m venv .venv
.venv/bin/python -m pip install -e '.[test]'
```

En una copia nueva del repositorio, incorpora primero los [18 TTF originales](sources/README.md).

## Construcción y validación

```sh
.venv/bin/python scripts/build.py verify-sources
.venv/bin/python scripts/build.py build-family
.venv/bin/pytest
mkdir -p build/reports
.venv/bin/fontbakery check-universal build/fonts/ttf/*.ttf \
  -x fontbakery_version -x fontdata_namecheck \
  --html build/reports/fontbakery-family.html
```

Abra `specimen/index.html` en un navegador después de construir la fuente. La lámina rápida se genera con HarfBuzz en `build/proofs/regular-glyphs.png`.

Los dos logos se insertan como caracteres de uso privado. [Códigos y uso de los símbolos](docs/simbolos.md).

## Puerta de aprobación

La aprobación de Regular y Bold está registrada en `approvals/regular-400-approved.txt`.

La especificación y las tareas trazables están en `openspec/changes/add-mangrovex-family/`.
