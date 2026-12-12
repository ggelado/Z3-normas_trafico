# 🧪 UNA PRUEBA DE VIBECODING GUIADO POR REQUISITOS

> **IDEA FUNDAMENTAL:** este proyecto es, ante todo, una **prueba de las capacidades del _vibecoding_ guiado por requisitos**. El sistema de auditoría lógica legislativa es el dominio de prueba: un problema real, exigente y con criterios de aceptación duros. Lo que se mide es qué puede construirse —y con qué calidad, rigor y trazabilidad— cuando se dirige a un agente de IA mediante especificaciones explícitas y verificables, en lugar de improvisación.

---

# Sistema de Auditoría Lógica Legislativa

Aplicación para **formalizar, analizar y verificar automáticamente la coherencia lógica de cuerpos normativos completos**. El sistema construye una representación formal de las disposiciones, la somete a verificación con Z3 y emite informes trazables para revisión jurídica.

> **Estado del proyecto:** documentación inicial completada. Implementación no iniciada.
> **Próximo hito:** Etapa 1 — entorno Python + Z3 y prototipo de verificación.
> **Textos legales:** los aportará el usuario más adelante. El sistema no los descarga ni los sustituye por paráfrasis; cuando lleguen, se verificarán contra el BOE y se formalizarán con modelos de IA bajo revisión humana.

## Corpus inicial

| Norma | Referencia | Rango |
|---|---|---|
| Ley sobre Tráfico, Circulación de Vehículos a Motor y Seguridad Vial | Real Decreto Legislativo 6/2015, de 30 de octubre | Legal |
| Reglamento General de Circulación | Real Decreto 1428/2003, de 21 de noviembre | Reglamentario |

El par ley/reglamento se elige deliberadamente: permite estudiar desarrollo reglamentario, habilitación legal y conflictos de jerarquía sobre un mismo ámbito material.

> **Los textos no se incluyen todavía.** El usuario los enviará más adelante para que distintos modelos de IA propongan las formalizaciones. Hasta entonces no se inventa ni se descarga contenido normativo por iniciativa del agente.

## Qué es y qué no es

**Es** un sistema de auditoría lógica: formaliza disposiciones, busca contraejemplos, mide redundancias, detecta reglas inoperantes y genera alertas de revisión.

**No es** un dictamen jurídico automático. La consistencia lógica no equivale a validez jurídica. Ningún resultado se presentará como declaración de invalidez de una norma.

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

## Documentación

| Documento | Contenido |
|---|---|
| [00 · Visión y alcance](./docs/00-vision-y-alcance.md) | Problema, objetivos, límites, criterios de éxito |
| [01 · Arquitectura](./docs/01-arquitectura.md) | Capas, stack, flujo de datos, estructura de repositorio |
| [02 · Fases del proyecto](./docs/02-fases.md) | Fases I–VII: de la adquisición al informe y la interfaz |
| [03 · Modelo formal](./docs/03-modelo-formal.md) | Esquema de disposición, modalidades deónticas, codificación Z3 |
| [04 · Motores de verificación](./docs/04-motores-de-verificacion.md) | Módulos A–F y orquestación del análisis global |
| [05 · Informes](./docs/05-informes.md) | Estructura del informe, clasificación y trazabilidad |
| [06 · Rigor y trazabilidad](./docs/06-rigor-y-trazabilidad.md) | Reglas de rigor, flujo de validación, métricas |
| [07 · Plan de ejecución](./docs/07-plan-de-ejecucion.md) | Etapas 1–9, entregables, puertas de decisión, riesgos |
| [08 · Glosario](./docs/08-glosario.md) | Vocabulario técnico y jurídico del proyecto |
| [09 · Instrucciones al agente](./docs/09-instrucciones-agente.md) | Reglas operativas para la IA desarrolladora |
| [ADR](./docs/adr/README.md) | Decisiones de arquitectura propuestas y su motivación |
| [Plantillas](./docs/plantillas/) | Plantilla de disposición formalizada e informe |
| [Esquema](./docs/esquema/disposicion.schema.json) | JSON Schema en borrador del registro de disposición |

## Orden de lectura recomendado

1. `00` para entender qué se busca y qué queda fuera.
2. `01` y `03` para entender cómo se representa una norma.
3. `04` para entender qué se comprueba exactamente.
4. `07` para saber en qué orden se construye.
5. `06` y `09` antes de escribir código.

## Estructura prevista del repositorio

```
z3-rgc/
├── README.md
├── docs/                  # este conjunto documental
├── corpus/                # textos oficiales, normalizados y versionados
├── formalizaciones/       # disposiciones formalizadas (YAML) y vocabulario
├── src/auditoria/         # código Python
├── tests/                 # pruebas unitarias, de integración y regresión
└── informes/              # salidas generadas
```

La estructura definitiva se valida en la Etapa 1 (ver `docs/01-arquitectura.md`).

## Arranque previsto (aún no disponible)

```bash
python -m auditoria.cli check --corpus corpus/piloto --date 2026-01-01
python -m auditoria.cli analyze --corpus corpus/piloto --out informes/piloto
```

## Convenciones

- Documentación y modelo de dominio en español; infraestructura puede usar inglés.
- Los cambios de alcance, esquema o semántica de un motor requieren un ADR nuevo o una revisión de uno existente.
- Este README es el índice maestro; si un documento contradice el plan fundacional, prevalece el plan y se corrige el documento.
