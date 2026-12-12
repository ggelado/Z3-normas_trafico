# 00 · Visión y alcance

> Resumen operativo. El documento rector es [10 · Objetivo principal y prioridades](./10-objetivo-principal-y-prioridades.md); el alcance del corpus y los módulos sancionadores se detalla en [11 · Adenda 1](./11-adenda-1-corpus-ampliado.md).

## 1. El problema

Un cuerpo normativo completo puede contener, bajo una lectura formal:

- disposiciones que producen consecuencias incompatibles en un mismo supuesto;
- reglas que nunca llegan a activarse porque sus condiciones son imposibles o sus excepciones las anulan;
- disposiciones que no aportan ninguna consecuencia nueva respecto del resto del sistema;
- disposiciones innecesarias o vaciadas de contenido por reformas posteriores;
- resultados normativos inesperados o aparentemente incoherentes con la finalidad de la regulación;
- implicaciones que obligan a revisar la interpretación de un artículo;
- supuestos que quedan sin cobertura normativa;
- tensiones entre norma legal y reglamento que no son necesariamente invalidez, pero sí materia de revisión;
- infracciones cuya tipificación, calificación, sanción o pérdida de puntos no se corresponde con el precepto aplicable;
- discrepancias entre la codificación administrativa (ARCI) y la norma vigente;
- problemas de competencia, plazos, notificaciones o garantías en el procedimiento sancionador;
- incompatibilidades entre requisitos legales y reglamentarios de autorizaciones de conducción;
- normas que han cambiado y deben aplicarse según la fecha de comisión de los hechos.

La comparación textual o el juicio de un modelo lingüístico no bastan para detectar estas propiedades. Se necesita una **representación formal**, una **base de conocimiento común** y **procedimientos de verificación**.

## 2. Objetivo general

Desarrollar una aplicación capaz de:

1. recibir y estructurar normas oficiales consolidadas e históricas;
2. formalizar disposiciones, infracciones y relaciones jurídicas con un modelo explícito y trazable;
3. integrarlas en una base normativa única;
4. verificar propiedades lógicas y documentales globales;
5. auditar el régimen sancionador y su procedimiento;
6. generar informes que permitan a un jurista revisar los hallazgos.

El análisis es **global**: el usuario no selecciona pares de artículos. El sistema construye el modelo completo, ejecuta una batería de comprobaciones y localiza los artículos, apartados y versiones implicados.

## 3. Los cinco niveles (separación obligatoria)

```mermaid
flowchart LR
    T["1. Texto normativo original<br/>transcripción literal y versionada"] --> I["2. Interpretación jurídica propuesta<br/>sujetos, supuestos, modalidades, excepciones"]
    I --> F["3. Formalización lógica<br/>predicados, reglas, condiciones"]
    F --> R["4. Resultado del análisis<br/>Z3, validaciones, contraejemplos"]
    R --> H["5. Validación humana<br/>revisión jurídica"]
    H -. "corrección" .-> I
```

Cada hallazgo debe poder recorrerse en los cinco sentidos: del resultado a la fórmula, de la fórmula al texto, y del texto a la interpretación registrada.

**Reglas de presentación:**

- Ningún resultado formal se redacta como conclusión definitiva sobre la validez jurídica de una norma.
- La jerarquía se analiza desde el principio, pero no se usa para silenciar una incompatibilidad.
- La ARCI se usa como contraste administrativo, nunca como norma.

## 4. Preguntas que el sistema debe responder

| Pregunta | Motor | Resultado típico |
|---|---|---|
| ¿Hay escenarios con consecuencias incompatibles? | A · Consistencia | `C1`–`C5` + contraejemplo + artículos |
| ¿Qué disposiciones no aportan consecuencias nuevas? | B · Redundancia | Total, parcial, equivalencia, inclusión |
| ¿Qué disposiciones no pueden activarse nunca? | C · Inoperancia | Condición imposible, excepción absorbente |
| ¿Qué se deriva necesariamente de qué? | D · Implicaciones | Grafo individual y colectivo |
| ¿Qué supuestos quedan sin regular? | E · Cobertura | Lagunas del modelo vs. posibles lagunas jurídicas |
| ¿Hay tensiones ley/reglamento, especialidad o habilitación? | F · Jerarquía | Conflictos, desarrollo, exceso, restricción |
| ¿Qué rango, competencia y límites tiene cada norma? | R · Registro | Ficha, mapas, reservas, alertas `J1`–`J6` |
| ¿Cada infracción tiene tipificación, calificación y sanción coherentes? | G · Infracciones y ARCI | Discrepancias de tipificación, sanción, puntos, código |
| ¿El procedimiento respeta competencia, plazos y garantías? | H · Procedimiento | Incompatibilidades y alertas por fase |
| ¿Los requisitos de conductores y autorizaciones son coherentes? | I · Conductores | Incompatibilidades y condiciones |
| ¿La versión aplicable corresponde a la fecha? | T · Temporalidad | Versión, vigencia, referencias desactualizadas |

## 5. Alcance

### Dentro del alcance

- **Corpus:** RDL 6/2015, RD 1428/2003, Ley 39/2015, RD 320/1994, RD 818/2009 y fichero ARCI, en sus versiones consolidadas e históricas relevantes.
- **Registro normativo:** ficha de rango, naturaleza, competencia, reservas y habilitaciones de cada norma.
- Estructura completa: artículos, apartados, letras, disposiciones adicionales, transitorias, derogatorias y finales.
- Referencias cruzadas entre disposiciones y entre normas.
- Relaciones explícitas de desarrollo, complemento, supletoriedad, especialidad, temporalidad y correspondencia ARCI.
- Formalización de disposiciones e infracciones; bloques piloto antes de extender al corpus completo.
- Motores globales A–F, módulos de dominio G–I, registro R y módulo transversal T.
- Dos modalidades de auditoría: ordenamiento vigente en una fecha y auditoría histórica a la fecha de comisión.
- Informes integrales, legibles por máquina y por personas.
- Interfaz para cargar, revisar, validar y analizar.

### Fuera del alcance (inicial)

- Emitir dictámenes de validez, nulidad o derogación.
- Sustituir la interpretación de un jurista.
- Incorporar todas las ramas del Derecho.
- Comprensión plena del lenguaje natural sin intervención humana.
- Razonamiento jurídico basado en reglas complejas con Prolog o demostraciones con Lean (se valoran en la Etapa 9).
- Conclusiones basadas en similitud textual o en puntuaciones de un modelo lingüístico.
- Declarar que una norma es «absurda» por un resultado extraño.
- Tratar la ARCI como norma o fundamento autónomo.

## 6. Supuestos y límites del enfoque

El sistema es riguroso **respecto de sus hipótesis**, no omnisciente. Deben quedar explícitos:

1. **Vocabulario cerrado.** Los predicados y sorts se definen y versionan. Un concepto nuevo obliga a ampliar el vocabulario, no a improvisar.
2. **Interpretación validada.** Cada disposición recibe una formalización revisada. Las alternativas se registran como hipótesis y no se ocultan.
3. **Universo de consultas finito.** Redundancia y cobertura se evalúan respecto de un universo `Q` declarado. Los resultados son relativos a `Q`.
4. **Mundo cerrado controlado.** Lo no formalizado no se presume regulado ni libre; se marca como fuera del modelo.
5. **Conocimiento jurídico explícito.** Principios, prevalencias, supletoriedad y excepciones se declaran y validan.
6. **Texto oficial como fuente.** Los textos los aporta el usuario y se verifican contra el BOE. No se construye sobre paráfrasis ni texto generado.
7. **ARCI no normativa.** La codificación administrativa no modifica, sustituye ni prevalece sobre la norma.
8. **Doble fecha.** El análisis distingue la fecha de corte del ordenamiento y la fecha de comisión de los hechos.
9. **Jerarquía visible.** La prevalencia se analiza y se explica, pero no se aplica silenciosamente.

## 7. Criterios de éxito (provisionales)

Se fijan en la Etapa 7, pero orientan el diseño:

| Criterio | Umbral orientativo |
|---|---|
| Defectos sembrados detectados en el piloto | ≥ 90 % |
| Códigos ARCI con correspondencia completa | 100 % de los revisados |
| Hallazgos con trazabilidad completa (texto → fórmula → resultado) | 100 % |
| Declaraciones automáticas de invalidez | 0 |
| Conflictos jerárquicos documentados con mecanismo de prevalencia | 100 % |
| Informes reproducibles byte a byte con las mismas entradas | 100 % |
| Revisión jurídica de formalizaciones del piloto | 100 % |
| Auditoría histórica reproducible a la fecha de hechos | 100 % |
| Tiempo de análisis del piloto | < 60 s |
| Tiempo de análisis del corpus completo | < 10 min (a medir) |

Los umbrales son objetivos de ingeniería, no garantías jurídicas.

## 8. Por qué este corpus

- Una **ley** y varios **reglamentos de desarrollo** permiten probar jerarquía, habilitación, especialidad y supletoriedad con material real.
- El ámbito de circulación es rico en supuestos condicionales, excepciones, sujetos y sanciones.
- La Ley 39/2015 aporta el marco general del procedimiento y obliga a modelar la supletoriedad.
- El RD 320/1994 permite estudiar un procedimiento especial con historia normativa y posibles desplazamientos.
- El RD 818/2009 conecta autorizaciones, requisitos psicofísicos, puntos y consecuencias administrativas.
- La ARCI obliga a distinguir codificación administrativa y fundamento jurídico.
- Existen versiones consolidadas e históricas accesibles en el BOE.
- El volumen es abordable por bloques y suficientemente grande para que el análisis global aporte valor.

## 9. Relación con el resto de la documentación

- [10 · Objetivo principal](./10-objetivo-principal-y-prioridades.md): finalidad y prioridades.
- [11 · Adenda 1](./11-adenda-1-corpus-ampliado.md): corpus y módulos sancionadores.
- [12 · Registro normativo](./12-registro-jerarquia-rango-competencia.md): rango, competencia y límites.
- [13 · Jerarquía normativa](./13-jerarquia-normativa-espanola.md): fundamentos.
- [01 · Arquitectura](./01-arquitectura.md)
- [03 · Modelo formal](./03-modelo-formal.md)
- [04 · Motores](./04-motores-de-verificacion.md)
- [07 · Plan de ejecución](./07-plan-de-ejecucion.md)
