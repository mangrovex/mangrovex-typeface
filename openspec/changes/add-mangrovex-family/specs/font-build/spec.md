## ADDED Requirements

### Requirement: Construcción local multiformato
El proyecto MUST generar localmente TTF, OTF y WOFF2 para cada una de las nueve variantes rectas y sus nueve cursivas mediante Python, FontTools y FontForge.

#### Scenario: COMP-006 Construcción de Regular 400
- **WHEN** están instaladas las dependencias y existe el TTF original Regular 400
- **THEN** el comando de construcción produce TTF, OTF y WOFF2 válidos de Mangrovex Regular 400

#### Scenario: COMP-007 Construcción de la familia completa
- **WHEN** Regular 400 ha sido aprobado y están presentes los 18 TTF originales
- **THEN** el comando de familia produce 54 binarios correspondientes a 18 variantes y tres formatos

### Requirement: Créditos y licencia
Cada fuente Mangrovex MUST preservar los créditos originales y la licencia SIL OFL 1.1, y MUST identificar a Manuel Vega Ulloa como autor del diseño derivado.

#### Scenario: COMP-008 Metadatos legales
- **WHEN** se inspeccionan las tablas de nombres de un binario generado
- **THEN** aparecen los créditos originales, la referencia a SIL OFL 1.1 y la atribución del diseño derivado a Manuel Vega Ulloa
