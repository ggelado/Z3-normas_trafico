# 02 · Fases del proyecto

Las fases describen **qué** se construye. El orden de ejecución y las puertas de decisión están en [07 · Plan de ejecución](./07-plan-de-ejecucion.md).

```mermaid
flowchart LR
    F1["I · Corpus"] --> F2["II · Formalización"]
    F2 --> F3["III · Modelo global"]
    F3 --> F4["IV · Motores A–F"]
    F4 --> F5["V · Análisis global"]
    F5 --> F6["VI · Informes"]
    F6 --> F7["VII · Interfaz"]
```

## Fase I · Adquisición y estructuración normativa

**Objetivo:** recibir los textos oficiales que aporte el usuario, verificarlos contra el BOE y convertirlos en una estructura común.

**Tareas**

1. Recibir las versiones oficiales consolidadas e históricas de:
   - RDL 6/2015, de 30 de octubre.
   - RD 1428/2003, de 21 de noviembre.
2. Conservar el original, la URL, la fecha de consulta y el hash.
3. Verificar la integridad y literalidad de lo recibido contra la sede oficial del BOE.
3. Parsear y extraer:
   - título, preámbulo (como contexto, no como norma), artículos, apartados, letras y subapartados;
   - disposiciones adicionales, transitorias, derogatorias y finales;
   - anexos, si los hubiera;
   - referencias a artículos, disposiciones y otras normas.
4. Asignar un identificador único y estable a cada disposición.
5. Registrar metadatos de vigencia: publicación, entrada en vigor, modificaciones y versión consolidada aplicable.
6. Conservar el histórico de versiones, no solo el texto vigente.

**Entregables**

- `corpus/normalized/<norma>/<version>.json` con estructura jerárquica.
- Manifiesto de fuentes y hashes.
- Informe de cobertura estructural (unidades detectadas vs. esperadas).
- Parser con fixtures y pruebas de regresión.

**Criterio de salida**

- El 100 % de las unidades de cada norma está identificado y enlazado a su texto.
- Las referencias cruzadas detectadas son revisables y tienen destino o marca de «no resuelta».
- Una muestra aleatoria de 20 disposiciones coincide literalmente con el BOE.

## Fase II · Formalización jurídica

**Objetivo:** definir el modelo de representación y formalizar un primer bloque temático validado por un jurista.

**Tareas**

1. Fijar el esquema de disposición ([03 · Modelo formal](./03-modelo-formal.md)).
2. Definir el vocabulario controlado: sorts, predicados, acciones, modalidades.
3. Seleccionar un bloque temático piloto presente en ambas normas.
4. Formalizar el bloque con asistencia de IA.
5. Revisar y validar cada formalización con criterio jurídico.
6. Registrar hipótesis interpretativas y alternativas descartadas.
7. Traducir el bloque a Z3 y comprobar que es satisfacible.

**Entregables**

- Esquema validado y JSON Schema.
- Vocabulario versión 0.1.
- Conjunto piloto de disposiciones formalizadas y validadas.
- Registro de hipótesis.
- Prueba de humo: el modelo piloto se construye y se consulta.

**Criterio de salida**

- Cada disposición del bloque tiene texto, fórmula y revisor identificados.
- No hay predicados sin definición ni fórmulas sin texto de origen.
- El modelo piloto es satisfacible o, si no lo es, la insatisfacibilidad está explicada.

## Fase III · Construcción del modelo global

**Objetivo:** integrar las disposiciones en una única base normativa con metadatos de jerarquía, tiempo y relaciones.

**Tareas**

1. Incorporar rangos: legal y reglamentario.
2. Modelar ámbitos de aplicación, especialidad y temporalidad.
3. Registrar derogaciones, remisiones, excepciones y habilitaciones.
4. Definir las relaciones de prevalencia aplicables y sus límites.
5. Parametrizar el modelo por fecha de corte.
6. Construir el grafo de disposiciones y su exportación.

**Entregables**

- Base normativa global (piloto y después corpus completo).
- Grafo de relaciones.
- Axiomas de jerarquía y prevalencia documentados.
- Modelo consultable por fecha.

**Criterio de salida**

- Toda disposición del modelo declara norma, rango y vigencia.
- Las relaciones de jerarquía no se usan como regla automática de invalidez.
- El modelo es satisfacible bajo las hipótesis registradas.

## Fase IV · Motores automáticos de verificación

**Objetivo:** implementar y probar por separado los seis módulos.

| Módulo | Comprobación |
|---|---|
| A · Consistencia | Compatibilidad global de consecuencias |
| B · Redundancia | Contribución lógica de cada disposición |
| C · Inoperancia | Activabilidad de cada disposición |
| D · Implicaciones | Consecuencias necesarias, individuales y colectivas |
| E · Cobertura | Supuestos no regulados en el universo definido |
| F · Jerarquía | Tensiones ley/reglamento y habilitación |

**Tareas**

1. Definir para cada motor su pregunta, prueba formal, técnica Z3 y formato de salida.
2. Implementar cada motor de forma aislada.
3. Sembrar defectos conocidos en un corpus de prueba y verificar la detección.
4. Medir falsos positivos y falsos negativos.
5. Documentar limitaciones y supuestos de cada motor.

**Entregables**

- Seis módulos con API estable.
- Batería de tests por motor.
- Informe de evaluación con defectos sembrados.
- Catálogo de limitaciones.

**Criterio de salida**

- Cada motor detecta sus defectos sembrados y no produce hallazgos en el corpus de control limpio.
- Los resultados son explicables con contraejemplo o justificación de ausencia.

## Fase V · Análisis global automático

**Objetivo:** ejecutar todo el análisis con una sola orden, sin comparación ingenua por parejas.

**Tareas**

1. Orquestar el pipeline: construcción, consistencia, perfiles, redundancia, inoperancia, implicaciones, cobertura y jerarquía.
2. Usar consultas incrementales y caché.
3. Implementar análisis de contribución por disposición.
4. Extraer cores insatisfacibles y subconjuntos maximales consistentes cuando sea necesario.
5. Garantizar orden y reproducibilidad de la salida.
6. Fijar presupuestos de tiempo y número de consultas.

**Entregables**

- Comando único de análisis.
- Pipeline con trazas y métricas.
- Bundle de reproducibilidad.

**Criterio de salida**

- El análisis del piloto termina dentro del presupuesto.
- Dos ejecuciones idénticas producen el mismo informe salvo metadatos de ejecución.
- No se realizan `O(n²)` comparaciones de disposiciones.

## Fase VI · Generación de informes

**Objetivo:** transformar resultados formales en informes estructurados, trazables y comprensibles.

**Tareas**

1. Definir el esquema del informe ([05 · Informes](./05-informes.md)).
2. Clasificar hallazgos según las cinco categorías del plan.
3. Incluir fórmula, hipótesis, contraejemplo y explicación.
4. Añadir grado de incertidumbre y recomendación de revisión.
5. Exportar JSON y Markdown; valorar HTML/PDF.
6. Incluir anexo técnico y hashes.

**Entregables**

- Generador de informes.
- Plantilla y ejemplo.
- Validación de que todo hallazgo tiene evidencia enlazada.

**Criterio de salida**

- Un jurista ajeno al proyecto puede localizar el artículo, entender la hipótesis y reproducir la consulta.
- Ningún informe afirma invalidez jurídica.

## Fase VII · Interfaz de usuario

**Objetivo:** permitir el trabajo real sobre el sistema sin editar ficheros a mano.

**Funciones mínimas**

- Cargar documentos y seleccionar fecha de corte.
- Consultar artículos y sus formalizaciones.
- Visualizar y editar predicados, con validación de esquema.
- Aprobar o rechazar propuestas de IA.
- Ejecutar análisis globales y ver progreso.
- Consultar relaciones, incompatibilidades y redundancias.
- Visualizar el grafo de disposiciones.
- Descargar informes y bundles.

**Entregables**

- Interfaz funcional.
- Control de acceso y registro de cambios si se despliega en red.
- Manual de uso.

**Criterio de salida**

- El flujo completo (cargar → revisar → analizar → descargar) se realiza sin tocar el sistema de ficheros.
- Toda edición queda registrada con autor y fecha.

## Dependencias entre fases

- No se inicia la Fase IV sin un bloque piloto validado (Fase II).
- No se inicia la Fase V sin los seis motores probados por separado.
- No se amplía el corpus (Etapa 8) sin superar la evaluación de la Etapa 7.
- Prolog y Lean se valoran solo después de estabilizar el núcleo (Etapa 9).
