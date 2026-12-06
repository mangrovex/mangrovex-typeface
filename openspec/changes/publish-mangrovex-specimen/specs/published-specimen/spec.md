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
