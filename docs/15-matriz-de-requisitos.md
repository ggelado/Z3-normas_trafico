# 15 · Matriz de requisitos y definición de «listo»

Este documento cierra la fase de definición: conecta cada requisito con el lugar donde se especifica, el criterio que lo verifica y su estado. Si un requisito no aparece aquí, no está definido; si aparece sin criterio, no es verificable.

## 1. Requisitos funcionales

| ID | Requisito | Especificado en | Criterio de aceptación | Estado |
|---|---|---|---|---|
| RF-01 | Incorporar el corpus de seis fuentes: RDL 6/2015, RD 1428/2003, Ley 39/2015, RD 320/1994, RD 818/2009 y ARCI | [00](./00-vision-y-alcance.md) §5, [02](./02-fases.md) Fase I, [11](./11-adenda-1-corpus-ampliado.md) §2 | Las seis fuentes están normalizadas, versionadas y con manifiesto | Definido; textos pendientes de aportación |
| RF-02 | Formalizar disposiciones con vínculo literal al texto y versión | [03](./03-modelo-formal.md) §3, [esquema/disposicion.schema.json](./esquema/disposicion.schema.json) | Toda disposición valida contra el esquema y tiene trazabilidad completa | Definido |
| RF-03 | Detectar contradicciones e incompatibilidades con taxonomía `C1`–`C5` | [04](./04-motores-de-verificacion.md) §1 | Cada hallazgo tiene categoría, contraejemplo y fórmula | Definido |
| RF-04 | Detectar redundancia y medir el aporte de cada disposición | [04](./04-motores-de-verificacion.md) §2 | Prueba de eliminación con diferencia de perfiles en `Q` | Definido |
| RF-05 | Detectar inoperancia y condiciones imposibles | [04](./04-motores-de-verificacion.md) §3 | Clasificación IN1–IN6 con prueba de activabilidad | Definido |
| RF-06 | Analizar implicaciones individuales y colectivas | [04](./04-motores-de-verificacion.md) §4 | Grafo de soporte con núcleo mínimo cuando se determine | Definido |
| RF-07 | Analizar cobertura y lagunas del universo | [04](./04-motores-de-verificacion.md) §5 | Clasificación de lagunas y métrica de cobertura de `Q` | Definido |
| RF-08 | Registrar rango, naturaleza, competencia, reservas y habilitaciones | [12](./12-registro-jerarquia-rango-competencia.md) §3–§4, [13](./13-jerarquia-normativa-espanola.md), [esquema/norma.schema.json](./esquema/norma.schema.json) | Ficha completa por norma, con fundamento y fuente | Definido |
| RF-09 | Analizar jerarquía, desarrollo, especialidad y supletoriedad sin ocultar conflictos | [04](./04-motores-de-verificacion.md) §6, [12](./12-registro-jerarquia-rango-competencia.md) §6 | Alertas `J1`–`J6` y `C5` con mecanismo de prevalencia | Definido |
| RF-10 | Auditar infracciones, calificaciones, sanciones, puntos y correspondencia ARCI | [04](./04-motores-de-verificacion.md) §7, [esquema/infraccion.schema.json](./esquema/infraccion.schema.json) | Comprobaciones G1–G10 con evidencia por código | Definido |
| RF-11 | Auditar el procedimiento sancionador por fases | [04](./04-motores-de-verificacion.md) §8 | Comprobaciones H1–H12 con norma aplicable y plazo | Definido |
| RF-12 | Auditar conductores, autorizaciones y pérdida de puntos | [04](./04-motores-de-verificacion.md) §9 | Comprobaciones I1–I10 y estados de la autorización | Definido |
| RF-13 | Resolver versiones y remisiones por fecha | [03](./03-modelo-formal.md) §9, [04](./04-motores-de-verificacion.md) §10 | Comprobaciones T1–T10 y versión aplicable única | Definido |
| RF-14 | Producir informes integrales, legibles y reproducibles | [05](./05-informes.md) | Todo hallazgo tiene evidencia; bundle con hashes | Definido |
| RF-15 | Permitir validación humana de toda formalización | [06](./06-rigor-y-trazabilidad.md) §3, [09](./09-instrucciones-agente.md) | Ninguna propuesta de IA entra sin estado `validada` | Definido |
| RF-16 | Distinguir fecha de corte y fecha de hechos | [03](./03-modelo-formal.md) §9, [ADR-0008](./adr/0008-doble-fecha.md) | Auditoría histórica reproducible | Definido |
| RF-17 | Análisis global sin comparación por parejas | [04](./04-motores-de-verificacion.md) §12, [ADR-0006](./adr/0006-analisis-global.md) | Complejidad `O(n · \|Q\|)` y pipeline incremental | Definido |
| RF-18 | Interfaz para cargar, revisar, validar y analizar | [02](./02-fases.md) Fase VII | Flujo completo sin editar ficheros a mano | Definido; implementación futura |
| RF-19 | Base común de predicados para formalizaciones Z3 | [16](./16-reglas-formalizacion-logica-z3.md) §7-8, [predicados-comunes](./predicados-comunes.yaml) | Todo predicado usado en una formalización Z3 debe estar registrado en la base común; los valores numéricos van como argumentos independientes | Definido |

## 2. Requisitos no funcionales

| ID | Requisito | Especificado en | Criterio de aceptación | Estado |
|---|---|---|---|---|
| RNF-01 | Determinismo: mismas entradas, mismo resultado | [01](./01-arquitectura.md) §6 | Dos ejecuciones idénticas producen el mismo informe salvo metadatos | Definido |
| RNF-02 | Trazabilidad texto → interpretación → fórmula → resultado → validación | [06](./06-rigor-y-trazabilidad.md) §2 | Cadena navegable en todo hallazgo | Definido |
| RNF-03 | Prohibición de lenguaje de invalidez | [05](./05-informes.md) §2, [09](./09-instrucciones-agente.md) §4 | Revisión de lenguaje y clasificación | Definido |
| RNF-04 | No inventar ni descargar textos jurídicos | [09](./09-instrucciones-agente.md) §2, [`AGENTS.md`](../AGENTS.md) §3 | Marcador de pendiente cuando falte texto | Definido |
| RNF-05 | Rendimiento presupuestado | [00](./00-vision-y-alcance.md) §7, [07](./07-plan-de-ejecucion.md) | Piloto < 60 s; corpus completo < 10 min (a medir) | Definido; umbrales a validar en Etapa 7 |
| RNF-06 | Reproducibilidad con bundle versionado | [01](./01-arquitectura.md) §6, [05](./05-informes.md) §6 | Hash de entradas y versiones fijadas | Definido |
| RNF-07 | Python tipado, lint y tests | [09](./09-instrucciones-agente.md) §7, [`AGENTS.md`](../AGENTS.md) §7 | `mypy`, `ruff` y `pytest` sin errores | Definido; entorno pendiente |
| RNF-08 | Esquemas ejecutables para norma, disposición e infracción | [esquema/](./esquema/) | Los tres JSON Schema validan los ejemplos | Cumplido en documentación |
| RNF-09 | Versionado semántico de esquema y vocabulario | [14](./14-flujo-git-flow.md) §6 | Cambio incompatible sube `MAJOR` | Definido |
| RNF-10 | Git Flow desde la Etapa 1 | [14](./14-flujo-git-flow.md) | `main`, `develop`, `feature/*`, `release/*`, `hotfix/*` | Definido; no aplicado en Etapa 0 |
| RNF-11 | Sin estado global mutable del solver | [09](./09-instrucciones-agente.md) §7 | Revisión de código | Definido |
| RNF-12 | Tests deterministas y sin red en unitarios | [09](./09-instrucciones-agente.md) §7 | Ejecución repetible sin red | Definido |
| RNF-13 | Predicados únicos y numéricos comparables | [16](./16-reglas-formalizacion-logica-z3.md) §6-7, [predicados-comunes](./predicados-comunes.yaml) | Ningún predicado duplicado con significado distinto; los atributos numéricos son argumentos independientes | Definido |

## 3. Invariantes del proyecto

Los invariantes de [`AGENTS.md`](../AGENTS.md) §3 son requisitos de aceptación permanentes. Ningún cambio puede violarlos, aunque mejore otra métrica.

| Invariante | Verificación |
|---|---|
| No inventar texto jurídico | Marcadores de pendiente y trazabilidad |
| Trazabilidad completa | Esquema + informe |
| No declarar invalidez, nulidad ni derogación | Lenguaje del informe |
| Jerarquía desde el inicio sin ocultar conflictos | `C5` + `J1`–`J6` |
| Cinco categorías `C1`–`C5` | Motor A |
| ARCI no es norma | Esquema de infracción + motor G |
| Dos fechas | Parámetros del pipeline |
| No concluir por similitud textual | Motor B |
| No resolver por parejas | Pipeline global |
| Hipótesis explícitas | Registro `hipotesis` |
| `unknown` no es `sat`/`unsat` | Clasificación del informe |
| La IA propone; el humano valida | Estado `validada` |

## 4. Puertas de decisión

| Puerta | Criterio | Documento |
|---|---|---|
| G1 | La representación funciona y detecta defectos sembrados | [07](./07-plan-de-ejecucion.md) Etapa 1 |
| G2 | El piloto está validado jurídicamente y la ARCI corresponde | [07](./07-plan-de-ejecucion.md) Etapa 4 |
| G3 | Los motores funcionan juntos y el informe es útil | [07](./07-plan-de-ejecucion.md) Etapa 6 |
| G4 | La calidad alcanza los umbrales | [07](./07-plan-de-ejecucion.md) Etapa 7 |
| G5 | El corpus completo es viable | [07](./07-plan-de-ejecucion.md) Etapa 8 |

## 5. Decisiones abiertas y dependencias

| Tema | Estado | Efecto |
|---|---|---|
| Textos legales del corpus | Pendientes de aportación del usuario | Bloquea la Etapa 2, no la Etapa 1 |
| Umbrales definitivos de calidad | Se fijan en la Etapa 7 | Ajustables sin cambiar la arquitectura |
| Bloque piloto integrado | Propuesto: exceso de velocidad | Confirmar al recibir los textos |
| Prolog y Lean | Diferidos a la Etapa 9 | No afectan al núcleo |
| Despliegue de la interfaz | Fase VII | No afecta a la definición del núcleo |
| Licencia del repositorio | No definida | Decidir antes de publicar |

## 6. Definición de «listo para comenzar»

La Etapa 1 puede iniciarse cuando se cumplen estas condiciones:

- [x] Objetivo, prioridades y jerarquía están definidos ([10](./10-objetivo-principal-y-prioridades.md)).
- [x] El corpus y los módulos están acotados ([00](./00-vision-y-alcance.md), [11](./11-adenda-1-corpus-ampliado.md)).
- [x] La arquitectura y el stack están decididos ([01](./01-arquitectura.md), [ADR-0001](./adr/0001-stack-python-z3.md)).
- [x] El modelo de datos tiene esquemas ejecutables y ejemplos validados.
- [x] Los motores, sus preguntas y sus salidas están especificados ([04](./04-motores-de-verificacion.md)).
- [x] El plan, las puertas y los riesgos están definidos ([07](./07-plan-de-ejecucion.md)).
- [x] El flujo de trabajo y el versionado están definidos ([14](./14-flujo-git-flow.md)).
- [x] Las decisiones estructurales tienen ADR ([adr/](./adr/README.md)).
- [x] Las reglas para agentes están escritas ([`AGENTS.md`](../AGENTS.md), [09](./09-instrucciones-agente.md)).
- [ ] Los textos legales se han recibido y verificado (requisito de la Etapa 2).
- [ ] El entorno Python + Z3 está creado (primera tarea de la Etapa 1).

Las dos casillas abiertas no impiden comenzar: la Etapa 1 usa disposiciones sintéticas y la Etapa 2 espera los textos.

## 7. Relación con el resto de la documentación

- [00 · Visión y alcance](./00-vision-y-alcance.md)
- [07 · Plan de ejecución](./07-plan-de-ejecucion.md)
- [10 · Objetivo principal](./10-objetivo-principal-y-prioridades.md)
- [14 · Flujo de trabajo](./14-flujo-git-flow.md)
- [`AGENTS.md`](../AGENTS.md)
