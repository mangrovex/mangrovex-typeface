# Diseño técnico: Mangrovex v0.1.0

## Contexto

El repositorio parte vacío. El proceso debe ser local, reproducible y auditable, con Regular 400 como patrón antes de extenderlo a las demás variantes.

## Objetivos / No objetivos

Objetivos: transformar de forma determinista los glifos definidos, conservar el resto, producir tres formatos por variante y aportar evidencia visual y automatizada.

No objetivos: rediseño general de Montserrat Alternates, edición manual opaca o publicación antes de la puerta de aprobación.

## Decisiones

### D1. Entradas inmutables y salidas regenerables

Los 18 TTF originales se leen desde `sources/` y nunca se sobrescriben; todo derivado se escribe en `build/`.

*Alternativa descartada:* editar directamente los originales, porque impide auditar y repetir el cambio.

### D2. Regular 400 es el maestro de aceptación

Se construye, prueba y renderiza primero Regular. La propagación a las demás variantes queda detrás de una aprobación visual humana.

*Alternativa descartada:* procesar las 18 variantes de inmediato, porque multiplicaría errores de diseño aún no validados.

### D3. FontForge edita contornos y FontTools verifica/normaliza

Un script Python ejecutado con el módulo de FontForge realiza copias, transformaciones y booleanos. FontTools inspecciona tablas, nombres, cobertura, sustituciones GSUB y genera WOFF2.

*Alternativa descartada:* manipular todos los contornos sólo con XML TTX, por ser frágil para operaciones geométricas y booleanas.

### D4. Contornos originales de `e` y `x`

La revisión aprobada conserva `e` y `x` como dos glifos del TTF original de cada peso y cursiva. Se retira la ligadura Mangrovex de las pruebas anteriores.


### D5. Preservación legal y de identidad

Se mantienen copyright, diseñadores y licencia originales; se añaden Manuel Vega Ulloa y el nombre Mangrovex en los campos apropiados sin atribuirle el diseño original.

*Alternativa descartada:* reemplazar los créditos, porque sería histórica y legalmente incorrecto.

## Modelo de datos

- Entrada: 18 TTF estáticos y su suma SHA-256 registrada.
- Configuración: versión, estilos, pesos y parámetros geométricos.
- Intermedio: TTF Mangrovex validable.
- Salidas: TTF, OTF, WOFF2, reportes FontBakery y pruebas visuales.

## Seguridad

La construcción no ejecuta código proveniente de las fuentes. Las entradas se validan por formato y se procesan en rutas conocidas del repositorio.

## Riesgos

| Riesgo | Mitigación |
|---|---|
| Arcos pierden coherencia entre pesos | Parámetros relativos a UPM y comparación visual por peso |
| Rotaciones alteran sidebearings | Recentrado explícito y pruebas métricas |
| `ex` no se percibe como flecha | Lámina comparativa en varios tamaños y puerta humana |
| FontForge y FontTools difieren al compilar | Reapertura y validación del binario final con ambos |
| Regresión en caracteres conservados | Hash de contornos/tablas relevantes fuera del conjunto modificado |

## Preguntas abiertas

La revisión del logo de Manexware fija la referencia para Regular: arcos continuos sin salientes en `m` y `n`, `w` como giro de `m`, y flecha sugerida por el espacio entre los contornos de `e` y `x`, sin banda.

- ¿Cuál de las distribuciones oficiales de Montserrat Alternates aporta exactamente los 18 TTF que el autor considera “originales”?
- ¿Qué intensidad y ubicación final tendrá la flecha negativa de `ex` tras la revisión visual?
