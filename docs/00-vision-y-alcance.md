# 00 · Visión y alcance

## 1. El problema

Un cuerpo normativo completo puede contener, bajo una lectura formal:

- disposiciones que producen consecuencias incompatibles en un mismo supuesto;
- reglas que nunca llegan a activarse porque sus condiciones son imposibles o sus excepciones las anulan;
- disposiciones que no aportan ninguna consecuencia nueva respecto del resto del sistema;
- implicaciones que obligan a revisar la interpretación de un artículo;
- supuestos que quedan sin cobertura normativa;
- tensiones entre norma legal y reglamento que no son necesariamente invalidez, pero sí materia de revisión.

La comparación textual o el juicio de un modelo lingüístico no bastan para detectar estas propiedades. Se necesita una **representación formal** y **procedimientos de verificación**.

## 2. Objetivo general

Desarrollar una aplicación capaz de:

1. adquirir y estructurar normas oficiales consolidadas e históricas;
2. formalizar sus disposiciones con un modelo explícito y trazable;
3. integrarlas en una base normativa única;
4. verificar propiedades lógicas globales;
5. generar informes que permitan a un jurista revisar los hallazgos.

El análisis es **global**: el usuario no selecciona pares de artículos. El sistema construye el modelo completo, ejecuta una batería de comprobaciones y localiza los artículos implicados.

## 3. Los tres niveles (separación obligatoria)

```mermaid
flowchart TD
    T["1. Texto jurídico original<br/>transcripción literal y versionada"] --> I["2. Interpretación y formalización<br/>sujetos, supuestos, modalidades, excepciones"]
    I --> V["3. Verificación lógica<br/>Z3: consistencia, implicación, cobertura"]
    V --> R["Resultado formal<br/>con hipótesis y contraejemplos"]
    R -. "nunca de forma automática" .-> J["Calificación jurídica<br/>revisión humana"]
```

Cada hallazgo debe poder recorrerse en los tres sentidos: del resultado a la fórmula, de la fórmula al texto, y del texto a la interpretación registrada.

**Regla de presentación:** ningún resultado formal se redacta como conclusión definitiva sobre la validez jurídica de una norma.

## 4. Preguntas que el sistema debe responder

| Pregunta | Motor | Resultado típico |
|---|---|---|
| ¿Hay escenarios con consecuencias incompatibles? | A · Consistencia | Contraejemplo + artículos implicados |
| ¿Qué disposiciones no aportan consecuencias nuevas? | B · Redundancia | Redundancia total, parcial, equivalencia, inclusión |
| ¿Qué disposiciones no pueden activarse nunca? | C · Inoperancia | Condición imposible, excepción absorbente, sin ámbito |
| ¿Qué se deriva necesariamente de qué? | D · Implicaciones | Grafo de implicaciones individuales y colectivas |
| ¿Qué supuestos quedan sin regular? | E · Cobertura | Lagunas del modelo vs. posibles lagunas jurídicas |
| ¿Hay tensiones ley/reglamento? | F · Jerarquía | Alertas de exceso, restricción o falta de habilitación |

## 5. Alcance

### Dentro del alcance

- Corpus inicial: RDL 6/2015 y RD 1428/2003, en sus versiones consolidadas e históricas relevantes.
- Estructura completa: artículos, apartados, letras, disposiciones adicionales, transitorias, derogatorias y finales.
- Referencias cruzadas entre disposiciones y entre normas.
- Formalización de un bloque temático piloto antes de extender al corpus completo.
- Seis motores de verificación y un orquestador global.
- Informes en formato legible por máquina y por personas.
- Interfaz para cargar, revisar, validar y analizar.

### Fuera del alcance (inicial)

- Emitir dictámenes de validez, nulidad o derogación.
- Sustituir la interpretación de un jurista.
- Analizar normas distintas de las dos seleccionadas.
- Comprensión plena del lenguaje natural sin intervención humana.
- Razonamiento jurídico basado en reglas complejas con Prolog o demostraciones con Lean (se valoran en la Etapa 9).
- Conclusiones basadas en similitud textual o en puntuaciones de un modelo lingüístico.

## 6. Supuestos y límites del enfoque

El sistema es riguroso **respecto de sus hipótesis**, no omnisciente. Deben quedar explícitos:

1. **Vocabulario cerrado.** Los predicados y sorts disponibles se definen y versionan. Una norma que requiera un concepto nuevo obliga a ampliar el vocabulario, no a improvisar.
2. **Interpretación única validada.** Cada disposición recibe una formalización revisada por un jurista. Las interpretaciones alternativas se registran como hipótesis, no se ocultan.
3. **Universo de consultas finito.** La redundancia y la cobertura se evalúan respecto de un universo `Q` de escenarios y consecuencias declarado. Los resultados son relativos a `Q`, y así se informa.
4. **Mundo cerrado controlado.** Lo no formalizado no se presume regulado ni libre; se marca como fuera del modelo.
5. **Conocimiento jurídico explícito.** No se presupone sentido común jurídico: principios, prevalencias y excepciones se declaran.
6. **Texto oficial como fuente.** Los textos los aporta el usuario y se verifican contra el BOE. Ninguna formalización se construye sobre una paráfrasis no verificada ni sobre texto generado por el agente.

## 7. Criterios de éxito (provisionales)

Se fijan en la Etapa 7, pero orientan el diseño:

| Criterio | Umbral orientativo |
|---|---|
| Defectos sembrados detectados en el piloto | ≥ 90 % |
| Hallazgos con trazabilidad completa (texto → fórmula → resultado) | 100 % |
| Declaraciones automáticas de invalidez | 0 |
| Informes reproducibles byte a byte con las mismas entradas | 100 % |
| Revisión jurídica de formalizaciones del piloto | 100 % |
| Tiempo de análisis del piloto | < 60 s |
| Tiempo de análisis del corpus completo | < 10 min (a medir) |

Los umbrales son objetivos de ingeniería, no garantías jurídicas.

## 8. Por qué estas dos normas

- Una **ley** y su **reglamento de desarrollo** permiten probar jerarquía, habilitación y especialidad con material real.
- El ámbito de circulación es rico en supuestos condicionales, excepciones, sujetos y sanciones.
- Existen versiones consolidadas e históricas accesibles en el BOE.
- El volumen es abordable para un piloto y suficientemente grande para que el análisis global aporte valor.

## 9. Relación con el plan fundacional

Este documento resume la visión del plan. Los detalles operativos están en:

- [01 · Arquitectura](./01-arquitectura.md)
- [03 · Modelo formal](./03-modelo-formal.md)
- [04 · Motores](./04-motores-de-verificacion.md)
- [07 · Plan de ejecución](./07-plan-de-ejecucion.md)
