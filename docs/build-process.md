# Proceso de construcción

## Entradas

Los 18 TTF estáticos proceden del repositorio oficial de Montserrat en el commit registrado en `sources/PROVENANCE.md`. `scripts/build.py verify-sources` compara cada entrada con `sources/SHA256SUMS` antes de construir.

## Etapa de contornos

FontForge ejecuta `scripts/fontforge_regular.py`:

1. construye `m` con doble arco superior y grosor ajustado por peso;
2. rota `m` 180° para producir `w`;
3. escala esas estructuras a las cajas originales de `M` y `W`;
4. construye `n` con un arco superior, lo amplía proporcionalmente para `N` y lo rota para `u`;
5. deriva `a` y `g` de la `o` del mismo estilo, con un asta corta y un gancho respectivamente, y dibuja una `r` de hombro redondeado;
6. aplica a los glifos rediseñados de las cursivas la inclinación de la fuente de origen.

## Etapa OpenType

FontTools:

- integra los contornos rediseñados y conserva `e`, `v`, `x` y las tablas de composición OpenType del TTF de origen;
- identifica la familia como Mangrovex 0.1.0;
- añade la atribución del diseño derivado a Manuel Vega Ulloa;
- conserva las tablas de posicionamiento originales cuando existen;
- sincroniza métricas y versión, elimina DSIG obsoleto y genera WOFF2.

FontForge convierte también el resultado final a OTF.

El ajuste óptico mide los ocho pares de `mangrovex` mediante HarfBuzz y FreeType. Busca una separación visible de 80 unidades y protege los puntos más cercanos con un mínimo de 48. Los ajustes aprobados para las cursivas se usan como mínimos de sus pares.

## Validación actual

- Pytest comprueba los 18 estilos, los contornos originales de `e` y `x` y la apertura de los 54 binarios.
- FontBakery universal revisa los 18 TTF y guarda el informe en `build/reports/fontbakery-family.html`.
- Se excluyen únicamente dos comprobaciones que requieren servicios externos: versión remota de FontBakery y unicidad en fontdata.com.

## Revisión visual

El espécimen HTML carga las 18 variantes WOFF2 y muestra los arcos, la relación entre `n` y `N` y la secuencia `ex` en cada estilo.
