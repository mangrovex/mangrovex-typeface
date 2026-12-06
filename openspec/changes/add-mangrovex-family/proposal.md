# Propuesta: construir Mangrovex v0.1.0

## Por qué

Crear una familia tipográfica propia con arcos en `m`, `w`, `M`, `W`, `n`, `N` y `u`. La revisión aprobada conserva `e` y `x` de Montserrat Alternates.

## ¿Debe existir?

Requisito solicitado por el autor del diseño, Manuel Vega Ulloa. Al ser un repositorio nuevo, la propuesta establece la primera fuente de verdad del producto.

## Qué cambia

- Se crea Mangrovex Regular 400 como referencia visual y técnica.
- Se definen transformaciones reproducibles para nueve pesos y sus cursivas.
- Se generan TTF, OTF y WOFF2 localmente.
- Se añaden pruebas, FontBakery, espécimen HTML y documentación.
- Se preservan créditos de Montserrat Alternates y la licencia SIL OFL 1.1.

## Fuera de alcance

- Rediseñar caracteres distintos de los indicados.
- Añadir alfabetos o cobertura ausentes en las fuentes originales.
- Publicar las otras 17 variantes antes de aprobar Regular 400.
- Distribuir binarios de terceros sin verificar su procedencia y licencia.

## Riesgos y preguntas abiertas

- Faltan por incorporar los 18 TTF originales de Montserrat Alternates.
- Debe comprobarse si el nombre reservado de la OFL exige una denominación específica en los metadatos derivados.
- **SUPUESTO:** los nombres de entrada corresponden a nueve pesos estáticos, rectos e itálicos, de la distribución oficial de Montserrat Alternates.

## Impacto

- Specs afectadas: `font-build`, `glyph-design`, `quality`.
- Código: canal de construcción Python, pruebas y espécimen web.
- Dependencias: Python, FontTools, Brotli, pytest, FontForge y FontBakery.
- Licencias: SIL Open Font License 1.1; se conservarán créditos y avisos originales.
