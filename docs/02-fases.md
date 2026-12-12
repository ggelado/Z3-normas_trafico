# 02 · Fases del proyecto

Las fases describen **qué** se construye. El orden de ejecución, las prioridades y las puertas de decisión están en [07 · Plan de ejecución](./07-plan-de-ejecucion.md). El documento rector es [10 · Objetivo principal](./10-objetivo-principal-y-prioridades.md).

```mermaid
flowchart LR
    F1["I · Corpus<br/>5 normas + ARCI"] --> F2["II · Formalización<br/>disposiciones + infracciones"]
    F2 --> F3["III · Modelo global<br/>relaciones + jerarquía + tiempo"]
    F3 --> F4["IV · Motores<br/>A–F · G–I · R · T"]
    F4 --> F5["V · Análisis global"]
    F5 --> F6["VI · Informe integral"]
    F6 --> F7["VII · Interfaz"]
```

## Fase I · Adquisición y estructuración

**Objetivo:** recibir las fuentes que aporte el usuario, verificarlas contra el BOE y convertirlas en una estructura común.

**Fuentes**

| # | Fuente | Naturaleza |
|---|---|---|
| 1 | RDL 6/2015, Ley de Tráfico | Norma legal |
| 2 | RD 1428/2003, Reglamento de Circulación | Norma reglamentaria |
| 3 | Ley 39/2015, Procedimiento Administrativo Común | Norma legal |
| 4 | RD 320/1994, procedimiento sancionador | Norma reglamentaria |
| 5 | RD 818/2009, Reglamento de Conductores | Norma reglamentaria |
| 6 | ARCI | Codificación administrativa |

**Tareas**

1. Recibir y almacenar originales con URL, fecha y hash.
2. Verificar literalidad contra el BOE antes de procesar.
3. Parsear y extraer:
   - título, artículos, apartados, letras y subapartados;
   - disposiciones adicionales, transitorias, derogatorias y finales;
   - anexos;
   - referencias a artículos, disposiciones y normas.
4. Extraer y normalizar la ARCI con su versión y fecha de actualización.
5. Asignar identificadores únicos y estables.
6. Registrar metadatos de vigencia y modificaciones.
7. Conservar versiones históricas, no solo el texto vigente.
8. Marcar la naturaleza de cada fuente: norma o codificación.

**Entregables**

- Corpus normalizado por norma y versión.
- ARCI normalizada y versionada.
- Manifiesto de fuentes y hashes.
- Informe de cobertura estructural.
- Parser con fixtures y pruebas de regresión.

**Criterio de salida**

- El 100 % de las unidades está identificado y enlazado a su texto.
- Las referencias no resueltas están marcadas.
- Una muestra de 20 disposiciones coincide literalmente con el BOE.
- La ARCI conserva versión, fecha y código por infracción.

## Fase II · Formalización jurídica

**Objetivo:** definir el modelo y formalizar un bloque piloto validado por un jurista.

**Tareas**

1. Fijar el esquema de disposición y de infracción ([03 · Modelo formal](./03-modelo-formal.md)).
2. Definir el vocabulario: sorts, predicados, acciones, modalidades y relaciones.
3. Seleccionar el bloque piloto integrado (ver Etapa 4 del plan).
4. Formalizar disposiciones con asistencia de IA.
5. Formalizar infracciones y códigos ARCI, vinculándolos a preceptos.
6. Declarar relaciones de desarrollo, complemento, supletoriedad, especialidad y temporalidad.
7. Revisar y validar cada formalización con criterio jurídico.
8. Registrar hipótesis y alternativas descartadas.
9. Traducir el bloque a Z3 y comprobar satisfacibilidad.

**Entregables**

- Esquema validado y JSON Schemas.
- Vocabulario 0.1.
- Disposiciones e infracciones formalizadas y validadas.
- Grafo de relaciones del piloto.
- Registro de hipótesis.
- Prueba de humo del modelo.

**Criterio de salida**

- Cada disposición e infracción tiene texto, fórmula y revisor.
- No hay predicados sin definición ni fórmulas sin origen.
- La ARCI no se usa como fundamento autónomo.
- El modelo piloto es satisfacible o la insatisfacibilidad está explicada.

## Fase III · Construcción del modelo global

**Objetivo:** integrar las fuentes en una base de conocimiento común con jerarquía, tiempo y relaciones explícitas.

**Tareas**

1. Incorporar rangos legal y reglamentario.
2. Construir el **registro R** de cada norma: ficha, rango, competencia, reservas y habilitaciones ([12](./12-registro-jerarquia-rango-competencia.md)).
3. Modelar desarrollo, habilitación, complemento y supletoriedad.
3. Modelar especialidad y temporalidad.
4. Registrar derogaciones, remisiones y excepciones.
5. Definir relaciones de prevalencia y sus límites.
6. Parametrizar el modelo por fecha de corte y fecha de hechos.
7. Construir el grafo de disposiciones, infracciones y códigos ARCI.
8. Verificar la coherencia del grafo de relaciones.

**Entregables**

- Base normativa global del piloto.
- Grafo de relaciones.
- Axiomas de jerarquía, supletoriedad y temporalidad documentados.
- Modelo consultable por fecha.

**Criterio de salida**

- Toda disposición declara norma, rango, naturaleza y vigencia.
- Toda relación está tipada y justificada.
- La jerarquía se analiza, pero no se usa para ocultar conflictos.
- La ARCI está vinculada a preceptos, sin rango normativo.

## Fase IV · Motores de verificación

**Objetivo:** implementar y probar por separado los motores, en el orden de prioridad del proyecto.

### Prioridad 1 · Coherencia

| Módulo | Comprobación |
|---|---|
| A · Consistencia | Contradicciones e incompatibilidades, taxonomía `C1`–`C5` |
| F · Jerarquía | Rango, desarrollo, habilitación, especialidad, prevalencia |
| R · Registro | Ficha, competencia, reservas, habilitaciones, alertas `J1`–`J6` |
| T · Temporalidad | Versiones, vigencia, remisiones desactualizadas |

### Prioridad 2 · Depuración

| Módulo | Comprobación |
|---|---|
| B · Redundancia | Contribución lógica y prueba de eliminación |
| C · Inoperancia | Condiciones imposibles, reglas no activables |
| D · Implicaciones | Relaciones individuales y colectivas |
| E · Cobertura | Supuestos no regulados en el universo |

### Prioridad 3 · Régimen sancionador

| Módulo | Comprobación |
|---|---|
| G · Infracciones y ARCI | Tipificación, calificación, sanción, puntos, correspondencia |
| H · Procedimiento | Competencia, plazos, garantías, recursos, ejecución |
| I · Conductores | Requisitos, autorizaciones, suspensiones, puntos |

**Tareas**

1. Definir para cada motor pregunta, prueba, técnica y salida.
2. Implementar de forma aislada.
3. Sembrar defectos conocidos y verificar detección.
4. Medir falsos positivos y negativos.
5. Documentar límites y supuestos.

**Entregables**

- Motores con API estable.
- Batería de tests por motor.
- Informe de evaluación con defectos sembrados.
- Catálogo de limitaciones.

**Criterio de salida**

- Cada motor detecta sus defectos y no falla en el corpus de control.
- Los resultados incluyen evidencia y contraejemplo o justificación.
- La jerarquía no elimina hallazgos.
- La ARCI se contrasta, no se usa como norma.

## Fase V · Análisis global automático

**Objetivo:** ejecutar todo el análisis con una sola orden, sin comparación por parejas.

**Tareas**

1. Orquestar el pipeline: modelo, coherencia, perfiles, depuración, sanciones, temporalidad.
2. Usar consultas incrementales y caché.
3. Implementar análisis de contribución por disposición.
4. Extraer cores y MSS cuando sea necesario.
5. Garantizar orden y reproducibilidad.
6. Fijar presupuestos de tiempo y consultas.

**Entregables**

- Comando único de análisis.
- Pipeline con trazas y métricas.
- Bundle de reproducibilidad.

**Criterio de salida**

- El análisis del piloto termina dentro del presupuesto.
- Dos ejecuciones idénticas producen el mismo informe salvo metadatos.
- No se realizan comparaciones `O(n²)` de disposiciones.

## Fase VI · Informe integral

**Objetivo:** transformar resultados en informes estructurados, trazables y comprensibles.

**Tareas**

1. Definir el esquema del informe ([05 · Informes](./05-informes.md)).
2. Clasificar hallazgos (`C1`–`C5`, `S1`–`S5`, sancionadores, temporales).
3. Incluir fórmula, hipótesis, contraejemplo y explicación.
4. Incluir correspondencia ARCI, procedimiento y conductores.
5. Añadir incertidumbre y recomendación de revisión.
6. Exportar JSON y Markdown; valorar HTML/PDF.
7. Incluir anexo técnico y hashes.

**Entregables**

- Generador de informes.
- Plantilla y ejemplo.
- Validación de que todo hallazgo tiene evidencia.

**Criterio de salida**

- Un jurista ajeno puede localizar el artículo, entender la hipótesis y reproducir la consulta.
- Ningún informe afirma invalidez.
- La ARCI aparece como codificación, no como norma.

## Fase VII · Interfaz de usuario

**Objetivo:** permitir el trabajo real sin editar ficheros a mano.

**Funciones mínimas**

- Cargar documentos y seleccionar fecha de corte o de hechos.
- Consultar artículos, infracciones y formalizaciones.
- Visualizar y editar predicados, con validación de esquema.
- Aprobar o rechazar propuestas de IA.
- Ejecutar análisis globales y ver progreso.
- Consultar relaciones, incompatibilidades, redundancias y correspondencia ARCI.
- Visualizar el grafo de disposiciones e infracciones.
- Descargar informes y bundles.

**Entregables**

- Interfaz funcional.
- Registro de cambios si se despliega en red.
- Manual de uso.

**Criterio de salida**

- El flujo completo se realiza sin tocar el sistema de ficheros.
- Toda edición queda registrada con autor y fecha.

## Dependencias

- No se inicia la Fase IV sin un bloque piloto validado (Fase II).
- No se inicia la Fase V sin los motores de la prioridad 1 probados.
- La jerarquía se analiza desde la Fase III, no se difiere.
- No se amplía el corpus completo sin superar la evaluación.
- Prolog y Lean se valoran solo después de estabilizar el núcleo.
