## ADDED Requirements

### Requirement: Puerta visual de Regular
El proyecto MUST detener la extensión a las otras 17 variantes hasta que una persona responsable apruebe visualmente Mangrovex Regular 400.

#### Scenario: COMP-009 Regular pendiente de aprobación
- **WHEN** Regular 400 está construido pero no existe registro de aprobación humana
- **THEN** el comando de familia completa se niega a procesar las otras variantes

### Requirement: Validación automatizada
El proyecto MUST incluir pruebas automatizadas, FontBakery y un espécimen HTML que permitan verificar geometría, sustituciones, formatos, metadatos y presentación.

#### Scenario: COMP-010 Evidencia de calidad
- **WHEN** se ejecuta la validación de una variante construida
- **THEN** se producen resultados de pruebas automatizadas y FontBakery
- **AND** el espécimen HTML permite revisar los glifos distintivos, la ligadura y texto corrido
