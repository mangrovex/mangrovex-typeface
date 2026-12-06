## ADDED Requirements

### Requirement: Espécimen público
El repositorio MUST publicar el espécimen de Mangrovex v0.1.0 en GitHub Pages y enlazarlo desde el README.

#### Scenario: COMP-020 Acceso al espécimen en GitHub Pages
- **WHEN** se abre el enlace del README
- **THEN** el sitio sirve el espécimen y sus 18 WOFF2
- **AND** el espécimen muestra los símbolos U+E000 y U+E001

#### Scenario: COMP-021 Descarga del paquete oficial
- **WHEN** se activa la descarga en la cabecera del espécimen
- **THEN** se descarga el ZIP del release v0.1.0 con las 18 variantes y los dos símbolos

#### Scenario: COMP-022 Comparación por peso
- **WHEN** se abre la comparación de la familia
- **THEN** se muestran nueve filas con la recta y la cursiva de cada peso lado a lado
- **AND** las 18 muestras componen el texto inicial `mangrovex` seguido de U+E000 y U+E001 con su propia fuente

#### Scenario: COMP-023 Texto personalizado
- **WHEN** se edita el campo de texto del espécimen
- **THEN** las 18 muestras se actualizan en el momento y conservan ambos símbolos junto al texto

#### Scenario: COMP-024 Tamaño compartido
- **WHEN** se cambia el tamaño con el deslizador
- **THEN** las 18 muestras y sus símbolos cambian al mismo tamaño en píxeles, con la recta y la cursiva de cada peso en la misma fila

#### Scenario: COMP-025 Espaciado compartido
- **WHEN** se ajusta el deslizador de espacio entre letras
- **THEN** las 18 muestras aplican el mismo ajuste relativo al tamaño del texto y ambos símbolos conservan su separación
- **AND** el valor inicial es 0 %
