# 🧪 UNA PRUEBA DE VIBECODING GUIADO POR REQUISITOS

> **IDEA FUNDAMENTAL:** este proyecto es, ante todo, una **prueba de las capacidades del _vibecoding_ guiado por requisitos**. El sistema de auditoría lógica legislativa es el dominio de prueba: un problema real, exigente y con criterios de aceptación duros. Lo que se mide es qué puede construirse —y con qué calidad, rigor y trazabilidad— cuando se dirige a un agente de IA mediante especificaciones explícitas y verificables, en lugar de improvisación.

---

# Sistema de Auditoría Lógica Legislativa

Aplicación para **formalizar, analizar y verificar automáticamente la coherencia lógica y jurídica de cuerpos normativos completos**. El sistema construye una representación formal de las disposiciones, la somete a verificación con Z3 y emite informes trazables para revisión jurídica.

> **Objetivo principal, en este orden:**
> 1. Detectar contradicciones e incompatibilidades normativas.
> 2. Detectar normas redundantes, innecesarias, inoperantes o aparentemente absurdas.
> 3. Auditar el régimen sancionador: tipificación, calificación, sanciones, puntos y correspondencia ARCI.
>
> La jerarquía normativa se incorpora **desde el principio**, pero no se usa para ocultar un conflicto ni para declarar invalidez. Ver [10 · Objetivo principal](./docs/10-objetivo-principal-y-prioridades.md).

> **Estado del proyecto:** definición documental completa. Implementación no iniciada.
> **Próximo hito:** Etapa 1 — entorno Python + Z3 y prototipo de verificación.
> **Flujo de trabajo:** Git Flow documentado para la fase de implementación; durante la Etapa 0 se commitea sobre la rama principal.
> **Textos legales:** los aportará el usuario más adelante. El sistema no los descarga ni los sustituye por paráfrasis; cuando lleguen, se verificarán contra el BOE y se formalizarán con modelos de IA bajo revisión humana.

## Corpus

| # | Fuente | Referencia | Naturaleza | Rango |
|---|---|---|---|---|
| 1 | Ley de Tráfico y Seguridad Vial (RDL 6/2015) | — | Norma | Legal |
| 2 | Reglamento General de Circulación (RD 1428/2003) | — | Norma | Reglamentario |
| 3 | Ley 39/2015, Procedimiento Administrativo Común | BOE-A-2015-10565 | Norma | Legal |
| 4 | RD 320/1994, procedimiento sancionador de tráfico | BOE-A-1994-8985 | Norma | Reglamentario |
| 5 | RD 818/2009, Reglamento General de Conductores | BOE-A-2009-9481 | Norma | Reglamentario |
| 6 | Fichero ARCI, Relación Codificada de Infracciones | — | Codificación administrativa | No normativo |

El conjunto permite estudiar desarrollo reglamentario, habilitación legal, supletoriedad, especialidad, temporalidad y correspondencia entre infracciones y sanciones.

> **Los textos no se incluyen todavía.** El usuario los enviará más adelante para que distintos modelos de IA propongan las formalizaciones. Hasta entonces no se inventa ni se descarga contenido normativo por iniciativa del agente.

## Qué es y qué no es

**Es** un sistema de auditoría lógica y jurídica: formaliza disposiciones e infracciones, busca contraejemplos, mide redundancias, detecta reglas inoperantes, analiza jerarquía y audita el régimen sancionador.

**No es** un dictamen jurídico automático. La consistencia lógica no equivale a validez jurídica. Ningún resultado se presentará como declaración de invalidez de una norma. La ARCI no se trata como norma ni como fundamento autónomo.

## Principios irrenunciables

1. Toda formalización está vinculada al texto jurídico original.
2. Toda conclusión es reproducible (versiones, hipótesis y consultas quedan registradas).
3. Los contraejemplos se pueden reconstruir.
4. Las hipótesis interpretativas son explícitas.
5. Se distingue consistencia lógica de validez jurídica.
6. Se separan resultados demostrados de propuestas probabilísticas de la IA.
7. Se conservan las versiones históricas.
8. Ninguna disposición se declara redundante sin examinar su función jurídica.
9. No se concluye nada a partir de mera similitud textual.
10. La jerarquía se analiza desde el inicio, pero no se usa para silenciar incompatibilidades ni para declarar invalidez.
11. La ARCI se usa como contraste administrativo, nunca como norma ni como fundamento autónomo.
12. Toda auditoría sancionadora distingue la fecha de análisis de la fecha de comisión de los hechos.

## Documentación

| Documento | Contenido |
|---|---|
| [00 · Visión y alcance](./docs/00-vision-y-alcance.md) | Problema, objetivos, límites, criterios de éxito |
| [01 · Arquitectura](./docs/01-arquitectura.md) | Capas, stack, flujo de datos, estructura de repositorio |
| [02 · Fases del proyecto](./docs/02-fases.md) | Fases I–VII: de la adquisición al informe y la interfaz |
| [03 · Modelo formal](./docs/03-modelo-formal.md) | Esquema de disposición, infracción, modalidades y codificación Z3 |
| [04 · Motores de verificación](./docs/04-motores-de-verificacion.md) | Módulos A–F, G–I, T y orquestación global |
| [05 · Informes](./docs/05-informes.md) | Estructura del informe integral, clasificación y trazabilidad |
| [06 · Rigor y trazabilidad](./docs/06-rigor-y-trazabilidad.md) | Reglas de rigor, flujo de validación, métricas |
| [07 · Plan de ejecución](./docs/07-plan-de-ejecucion.md) | Etapas 1–9, entregables, puertas de decisión, riesgos |
| [08 · Glosario](./docs/08-glosario.md) | Vocabulario técnico y jurídico del proyecto |
| [09 · Instrucciones al agente](./docs/09-instrucciones-agente.md) | Reglas operativas para la IA desarrolladora |
| [10 · Objetivo principal](./docs/10-objetivo-principal-y-prioridades.md) | **Documento rector:** finalidad, prioridades y jerarquía desde el inicio |
| [11 · Adenda 1](./docs/11-adenda-1-corpus-ampliado.md) | Corpus ampliado, módulos G–I, ARCI y temporalidad |
| [99 · Registro unificado de leyes futuras y pendientes](./docs/99-leyes-futuras-pendientes.md) | Índice único de leyes futuras/pendientes para etapas posteriores; textos pendientes de aportación |
| [12 · Registro normativo](./docs/12-registro-jerarquia-rango-competencia.md) | Módulo R: rango, competencia, reservas y habilitaciones |
| [13 · Jerarquía normativa](./docs/13-jerarquia-normativa-espanola.md) | Fundamentos, categorías y advertencias |
| [14 · Flujo Git Flow](./docs/14-flujo-git-flow.md) | Ramas, versionado y publicación (desde la Etapa 1) |
| [15 · Matriz de requisitos](./docs/15-matriz-de-requisitos.md) | Requisitos, criterios, invariantes y definición de «listo» |
| [ADR](./docs/adr/README.md) | Decisiones de arquitectura propuestas y su motivación |
| [Plantillas](./docs/plantillas/) | Plantillas de norma, disposición, infracción e informe |
| [Esquemas](./docs/esquema/) | JSON Schema de norma, disposición e infracción |

## Orden de lectura recomendado

1. `10` para entender la finalidad, las prioridades y la regla de jerarquía.
2. `11` para conocer el corpus ampliado y los módulos sancionadores.
3. `12` y `13` para el registro normativo y los fundamentos de jerarquía.
4. `00` para entender qué se busca y qué queda fuera.
5. `01` y `03` para entender cómo se representa una norma y una infracción.
6. `04` para entender qué se comprueba exactamente.
7. `07` para saber en qué orden se construye.
8. `06`, `09`, `14` y `15` antes de escribir código.

## Estructura prevista del repositorio

```
z3-rgc/
├── README.md
├── docs/                  # este conjunto documental
├── corpus/                # normas y ARCI, normalizados y versionados
├── formalizaciones/       # disposiciones e infracciones formalizadas (YAML) y vocabulario
├── src/auditoria/         # código Python
├── tests/                 # pruebas unitarias, de integración y regresión
└── informes/              # salidas generadas
```

La estructura definitiva se valida en la Etapa 1 (ver `docs/01-arquitectura.md`).

## Arranque previsto (aún no disponible)

```bash
# Auditoría del ordenamiento vigente en una fecha
python -m auditoria.cli analyze --corpus corpus/piloto --date 2026-01-01

# Auditoría histórica a la fecha de comisión de los hechos
python -m auditoria.cli analyze --corpus corpus/piloto --facts-date 2025-06-15 --out informes/piloto
```

## Convenciones

- Documentación y modelo de dominio en español; infraestructura puede usar inglés.
- Los cambios de alcance, esquema o semántica de un motor requieren un ADR nuevo o una revisión de uno existente.
- Este README es el índice maestro. Si un documento contradice el [Objetivo principal](./docs/10-objetivo-principal-y-prioridades.md) o la [Adenda 1](./docs/11-adenda-1-corpus-ampliado.md), se corrige el documento y se deja constancia del cambio.
