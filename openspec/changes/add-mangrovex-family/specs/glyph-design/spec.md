## ADDED Requirements

### Requirement: Prueba de curvas en v, x y e
Mangrovex MUST presentar una prueba separada, en Regular y Bold, de `v`, `x` y `e` con curvas suaves y una comparación con las formas originales en `mangrovex`.

#### Scenario: COMP-017 Comparación de formas
- **WHEN** se genera la prueba
- **THEN** las formas actuales y las de prueba se muestran al mismo tamaño y los binarios de la familia siguen disponibles
- **AND** la `e` de prueba lleva una barra interior recta y horizontal

#### Scenario: COMP-018 Aplicación a la familia
- **WHEN** se construyen los 18 estilos a partir de las formas aprobadas
- **THEN** `e`, `v` y `x` usan los contornos originales de Montserrat Alternates
- **AND** la `g` conserva el arco superior continuo y el gancho barre hacia la izquierda como en la referencia

### Requirement: Simplificación de a, r y g
Mangrovex MUST dibujar una `a` y una `g` de un piso, con arcos afines a la `n`, y una `r` de hombro redondeado sin asta saliente.

#### Scenario: COMP-012 Formas simplificadas en la familia
- **WHEN** se compone `mangrovex` en cualquiera de los 18 estilos
- **THEN** la `a` y la `g` tienen un solo ojo, la `g` termina en un gancho abierto y la `r` nace del hombro sin saliente
- **AND** `a` y `g` parten del contorno de la `o` del mismo estilo, con un asta corta y un gancho descendente respectivamente

#### Scenario: COMP-013 Espaciado de los pares gr y ro
- **WHEN** se componen `gr` y `ro` con kerning activado en ExtraBold Italic o Black Italic
- **THEN** cada par tiene una separación adicional específica y el ajuste aprobado de `gr` se conserva

#### Scenario: COMP-014 Espaciado del par ng
- **WHEN** se compone `ng` con kerning activado en ExtraBold Italic
- **THEN** se aplica una separación adicional de 30 unidades de fuente solo en ese estilo

#### Scenario: COMP-015 Espaciado del par ro en Bold cursiva
- **WHEN** se compone `ro` con kerning activado en Bold Italic
- **THEN** el espacio separa el extremo de la `r` del contorno de la `o`

#### Scenario: COMP-016 Revisión final de mangrovex
- **WHEN** se compone `mangrovex` con kerning en los 18 estilos
- **THEN** los ocho pares se equilibran por la distancia visible entre contornos y las aperturas aprobadas se usan como mínimos
- **AND** la `g` tiene un gancho corto de curva continua y terminal redondeado

### Requirement: Formas distintivas de caja baja
Mangrovex MUST representar `m` con doble arco superior, `w` como rotación de 180 grados de `m`, `n` con arco superior simple y `u` con arco inferior simple.

#### Scenario: COMP-001 Glifos distintivos de caja baja
- **WHEN** se renderizan `m`, `w`, `n` y `u` en Mangrovex Regular 400
- **THEN** cada glifo presenta la geometría distintiva especificada
- **AND** `w` corresponde a un giro de 180 grados de `m` y `u` a un giro de 180 grados de `n`, incluidos los glifos activos en las cursivas

### Requirement: Formas distintivas de caja alta
Mangrovex MUST representar `M` como versión ampliada de `m` y `W` como versión ampliada de `w`.

#### Scenario: COMP-002 Glifos distintivos de caja alta
- **WHEN** se comparan `M` y `W` con sus equivalentes de caja baja en Regular 400
- **THEN** mantienen la misma lógica estructural a la altura y métricas de caja alta

### Requirement: N ampliada y ex separado
Mangrovex MUST ampliar proporcionalmente la `n` para construir `N` y componer `ex` como dos letras.

#### Scenario: COMP-011 Pruebas Regular y Bold
- **WHEN** se componen `n N ex` en Regular y Bold
- **THEN** `N` mantiene el arco de `n` a altura de mayúscula y `ex` se compone con las letras por separado

### Requirement: Conservación inicial de caracteres
Mangrovex SHALL conservar inicialmente los caracteres de Montserrat Alternates excepto los glifos explícitamente modificados y los metadatos necesarios para identificar la familia derivada.

#### Scenario: COMP-005 Conservación de glifos no afectados
- **WHEN** se comparan los contornos de entrada y salida fuera de los diez caracteres rediseñados y el glifo técnico `.notdef`
- **THEN** sus geometrías permanecen equivalentes
