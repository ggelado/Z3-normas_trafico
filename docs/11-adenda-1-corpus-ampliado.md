# 11 · Adenda 1 · Ampliación del corpus y del sistema

> **Documento de alcance.** Recibido el 2026-12-12. Amplía el corpus y añade módulos de infracciones, procedimiento sancionador y conductores. Se integra con el [Objetivo principal](./10-objetivo-principal-y-prioridades.md), que fija las prioridades y la regla de jerarquía desde el inicio.

## 1. Objeto de la ampliación

Incorporar nuevas disposiciones y fuentes de codificación relacionadas con tráfico, seguridad vial, conductores y procedimiento administrativo sancionador.

El sistema deberá analizar conjuntamente las normas, teniendo en cuenta:

- rango;
- ámbito material;
- relaciones de desarrollo;
- remisiones;
- especialidad;
- temporalidad;
- supletoriedad.

La finalidad es construir un modelo jurídico integrado para comprobar la coherencia de:

- circulación y seguridad vial;
- derechos y obligaciones de los usuarios;
- conductores y autorizaciones administrativas;
- tipificación y clasificación de infracciones;
- sanciones administrativas;
- procedimientos sancionadores;
- garantías administrativas;
- competencias de las autoridades;
- recursos y revisión administrativa.

## 2. Fuentes del corpus ampliado

| # | Fuente | Referencia BOE | Naturaleza | Rango |
|---|---|---|---|---|
| 1 | RDL 6/2015, Ley de Tráfico y Seguridad Vial | por verificar | Norma | Legal |
| 2 | RD 1428/2003, Reglamento General de Circulación | por verificar | Norma | Reglamentario |
| 3 | Ley 39/2015, Procedimiento Administrativo Común | BOE-A-2015-10565 | Norma | Legal |
| 4 | RD 320/1994, Reglamento de procedimiento sancionador en materia de tráfico | BOE-A-1994-8985 | Norma | Reglamentario |
| 5 | RD 818/2009, Reglamento General de Conductores | BOE-A-2009-9481 | Norma | Reglamentario |
| 6 | Fichero ARCI, Relación Codificada de Infracciones | por verificar | Codificación administrativa | No normativo |

**Regla de naturaleza:** las cinco primeras fuentes son normas jurídicas. La ARCI **no** es una disposición normativa autónoma y no recibe rango legal ni reglamentario. Se incorpora como instrumento de estructuración, clasificación y correspondencia.

## 3. Criterios por fuente

### 3.1. Ley 39/2015

Incorporación íntegra, texto consolidado y modificaciones sucesivas. Se formaliza con especial atención a:

- principios y garantías del procedimiento;
- derechos de los interesados;
- capacidad de obrar y representación;
- identificación y firma;
- registros y comunicaciones;
- plazos;
- notificaciones;
- obligación de resolver;
- silencio administrativo;
- iniciación de oficio y a solicitud;
- instrucción;
- prueba;
- audiencia;
- resolución;
- nulidad y anulabilidad;
- recursos administrativos;
- revisión de actos.

**Relación con tráfico:** la Ley 39/2015 no sustituye automáticamente al procedimiento especial de tráfico. El modelo debe representar la relación de **supletoriedad** y de **especialidad** conforme a las disposiciones aplicables, sin presuponer qué norma se aplica en cada fase. Esa determinación es un resultado del análisis, no un axioma de entrada.

### 3.2. RD 320/1994

Reglamento de procedimiento sancionador en materia de tráfico, circulación de vehículos a motor y seguridad vial. Se formaliza:

- ámbito de aplicación;
- denuncias obligatorias y voluntarias;
- contenido y requisitos de las denuncias;
- incoación;
- notificaciones;
- alegaciones;
- pruebas;
- instrucción;
- resolución;
- recursos;
- relaciones con actuaciones jurisdiccionales penales.

**Vigencia y compatibilidad:** se examina cada disposición con la legislación posterior, en especial el RDL 6/2015 y la Ley 39/2015. No se asume que sus referencias históricas sigan siendo aplicables en sus términos originales. Se identifican disposiciones:

- desplazadas;
- derogadas;
- modificadas;
- que deban interpretarse conforme a normas posteriores.

### 3.3. RD 818/2009

Reglamento General de Conductores. Se formaliza:

- permisos y licencias;
- requisitos de obtención;
- aptitudes psicofísicas;
- pruebas de aptitud;
- expedición de autorizaciones;
- vigencia;
- prórrogas;
- suspensión y pérdida de vigencia;
- nulidad y pérdida de validez;
- restricciones y adaptaciones;
- infracciones y sanciones;
- Registro de conductores e infractores.

Se relaciona con el RDL 6/2015, el RD 1428/2003 y, cuando proceda, la normativa europea sobre permisos de conducción.

### 3.4. ARCI

La ARCI se conserva con versión y fecha de actualización. Se usa para relacionar:

- conductas infractoras;
- preceptos legales;
- preceptos reglamentarios;
- artículos, apartados e incisos;
- calificación;
- gravedad;
- sanciones;
- pérdida de puntos;
- códigos administrativos.

**Límites estrictos:**

1. No es fundamento normativo independiente.
2. No prevalece sobre el texto legal o reglamentario.
3. No se le atribuye rango.
4. No se confunde la descripción administrativa con la fundamentación jurídica.
5. Cada código debe remitir a una disposición vigente y existir correspondencia entre conducta, precepto, calificación y consecuencia.

## 4. Corpus completo y relaciones

```mermaid
flowchart TD
    L39["Ley 39/2015<br/>procedimiento común"]
    LT["RDL 6/2015<br/>Ley de Tráfico"]
    RGC["RD 1428/2003<br/>Reglamento de Circulación"]
    RPC["RD 320/1994<br/>procedimiento sancionador"]
    RGCON["RD 818/2009<br/>Reglamento de Conductores"]
    ARCI["ARCI<br/>codificación administrativa"]

    LT -->|"desarrollo / complemento"| RGC
    LT -->|"desarrollo"| RGCON
    LT -->|"desarrollo procedimental"| RPC
    L39 -->|"supletoriedad / marco general"| RPC
    L39 -.->|"garantías generales"| LT
    RPC -->|"correspondencia"| ARCI
    LT -->|"tipificación"| ARCI
    RGC -->|"desarrollo"| ARCI
    RGCON -->|"autorizaciones"| LT
```

Las relaciones no se presuponen: se declaran, se validan y se versionan. La matriz inicial es:

| Origen | Destino | Relación | Nota |
|---|---|---|---|
| RDL 6/2015 | RD 1428/2003 | desarrollo / complemento | Circulación y seguridad vial |
| RDL 6/2015 | RD 818/2009 | desarrollo | Conductores y autorizaciones |
| RDL 6/2015 | RD 320/1994 | desarrollo procedimental | Régimen sancionador |
| RDL 6/2015 | Ley 39/2015 | especialidad / marco general | Procedimiento especial frente al común |
| RD 320/1994 | Ley 39/2015 | supletoriedad | Determinación por fase |
| Preceptos legales/reglamentarios | ARCI | correspondencia_codificacion | Nunca prevalencia |

## 5. Nuevo módulo G · Infracciones, sanciones y ARCI

Para cada infracción se comprueba:

| # | Comprobación | Pregunta formal |
|---|---|---|
| G1 | Tipificación legal | ¿Existe una disposición legal que tipifica la conducta? |
| G2 | Descripción de la conducta | ¿La conducta descrita coincide con el supuesto legal? |
| G3 | Condiciones de aplicación | ¿Coinciden las condiciones del código con las del precepto? |
| G4 | Calificación | ¿La calificación (leve/grave/muy grave) es la legalmente prevista? |
| G5 | Sanción | ¿La sanción está prevista legalmente y corresponde? |
| G6 | Puntos | ¿La pérdida de puntos tiene fundamento normativo? |
| G7 | Desarrollo reglamentario | ¿El precepto reglamentario desarrolla válidamente la previsión legal? |
| G8 | Correspondencia ARCI | ¿El código se corresponde con la disposición aplicable? |
| G9 | Duplicidades | ¿Hay códigos o sanciones duplicados o inconsistentes? |
| G10 | Versión temporal | ¿La versión usada corresponde a la fecha de comisión de los hechos? |

**Implementación:** las comprobaciones G1–G6 y G8–G10 combinan validación estructurada de datos con SMT para condiciones y consecuencias. G7 usa el modelo de desarrollo y habilitación. No todo se reduce a Z3: la correspondencia documental se valida con reglas explícitas y revisión.

**Salida:** discrepancia, código ARCI, precepto, versión, conducta, calificación, sanción, puntos y evidencia.

## 6. Nuevo módulo H · Procedimiento sancionador

Comprueba:

- competencia del órgano sancionador;
- competencia del órgano instructor;
- iniciación;
- requisitos de las denuncias;
- identificación del responsable;
- notificaciones;
- cómputo de plazos;
- derecho de defensa;
- alegaciones;
- admisión y práctica de pruebas;
- prescripción;
- caducidad;
- resolución;
- motivación;
- recursos;
- ejecución.

**Relaciones:** RDL 6/2015, RD 320/1994 y Ley 39/2015. El sistema determina qué regulación resulta aplicable en cada fase y cuándo opera la normativa general.

**Enfoque formal:** máquina de estados del procedimiento (`iniciado → instruido → resuelto → recurrido → ejecutado`), reglas de competencia, plazos como restricciones temporales y condiciones de validez de cada acto. Los incumplimientos se reportan como incompatibilidades o alertas, no como nulidades automáticas.

## 7. Nuevo módulo I · Conductores y autorizaciones

Comprueba:

- correspondencia entre requisitos legales y reglamentarios;
- condiciones para obtener permisos;
- vigencia;
- restricciones;
- suspensiones;
- pérdidas de vigencia;
- requisitos de aptitud;
- relaciones con infracciones y pérdida de puntos;
- consecuencias administrativas;
- incompatibilidades entre condiciones de distintas disposiciones.

**Enfoque formal:** estados de la autorización (`solicitada → expedida → vigente → prorrogada / suspendida / pérdida de vigencia / nula`), requisitos como guardas y compatibilidad entre condiciones.

## 8. Ampliación de las comprobaciones globales

| Código | Comprobación | Motor o componente |
|---|---|---|
| A | Consistencia global | A |
| B | Contradicciones entre normas de distinto rango | A + F |
| C | Contradicciones internas de cada norma | A |
| D | Redundancias e implicaciones | B + D |
| E | Disposiciones inoperantes | C |
| F | Condiciones de aplicación imposibles | C |
| G | Correspondencia infracciones–sanciones | G |
| H | Correspondencia ARCI–preceptos | G |
| I | Coherencia procedimiento especial / general | H + F |
| J | Coherencia temporal entre versiones | T |
| K | Remisiones incorrectas o desactualizadas | T |
| L | Posibles lagunas en procedimientos y sanciones | E + G + H |

La jerarquía no se limita a B: se analiza desde el inicio en el modelo y en el motor F, y se aplica a cualquier relación entre normas de distinto rango.

El Módulo R no es un motor de deducción: aporta a A, F y T las fichas de rango, competencia, reservas, habilitaciones y relaciones, y genera las alertas `J1`–`J6`.

## 9. Modelo temporal

Cada disposición tiene:

- fecha de publicación;
- fecha de entrada en vigor;
- fecha de modificación;
- fecha de derogación;
- período de vigencia;
- versión del texto;
- referencias a disposiciones modificativas.

Dos modalidades de auditoría:

1. **Ordenamiento vigente en una fecha determinada.**
2. **Auditoría histórica aplicable a la fecha de comisión de una infracción.**

La segunda es esencial para verificar infracciones y sanciones. El sistema no presume retroactividad: las reglas de aplicación temporal se declaran, se validan y se reportan.

## 10. Informe integral

Además de los hallazgos de coherencia y depuración, el informe incluye:

- incompatibilidades procedimentales;
- discrepancias entre infracciones codificadas y preceptos;
- posibles errores de calificación;
- discrepancias sancionadoras;
- problemas de vigencia temporal;
- referencias desactualizadas;
- correspondencia ARCI;
- incidencias de conductores y autorizaciones.

Cada hallazgo indica documentos, artículos, apartados y versiones implicados. Se distinguen defectos lógicos demostrados de cuestiones que requieren interpretación jurídica.

## 11. Relaciones jurídicas explícitas

No basta con añadir documentos a una base de datos. La IA debe construir relaciones explícitas entre disposiciones, especialmente:

- Ley de Tráfico ↔ Reglamento de Circulación;
- Ley de Tráfico ↔ Reglamento de Conductores;
- Ley de Tráfico ↔ Reglamento del procedimiento sancionador;
- Ley de Tráfico ↔ Ley 39/2015;
- Reglamento del procedimiento sancionador ↔ Ley 39/2015;
- preceptos legales/reglamentarios ↔ códigos ARCI.

Para cada relación se identifica si una disposición:

- desarrolla otra;
- complementa su contenido;
- tiene aplicación supletoria;
- establece condiciones;
- establece consecuencias específicas;
- prevalece por rango, especialidad o temporalidad.

La jerarquía, la especialidad y la temporalidad se incorporan al modelo formal desde el principio. No se presume que todas las normas tengan idéntico rango ni que toda relación se resuelva por simple comparación lógica.

## 12. Objetivo final ampliado

Disponer de un sistema de auditoría lógica y jurídica del conjunto normativo español de tráfico y seguridad vial, capaz de:

- cargar y actualizar las fuentes;
- formalizar sus disposiciones;
- ejecutar un análisis global automatizado;
- detectar defectos de coherencia, redundancias, incompatibilidades, problemas de tipificación y discrepancias con la codificación administrativa;
- generar informes reproducibles y trazables hasta el texto original.

## 13. Criterios de aceptación de la adenda

- Las seis fuentes están identificadas con su naturaleza y versión.
- La ARCI no se usa como fundamento normativo.
- Cada código ARCI tiene precepto, conducta, calificación, sanción y fecha.
- Las relaciones ley/reglamento están declaradas y validadas.
- El procedimiento distingue norma especial y supletoria por fase.
- La auditoría puede ejecutarse a la fecha de hechos.
- Todo hallazgo identifica documento, artículo, apartado y versión.
- La jerarquía se analiza, pero no declara invalidez.
