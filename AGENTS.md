# AGENTS.md · Instrucciones para agentes de IA

Este repositorio construye un **sistema de auditoría lógica y jurídica de la normativa de tráfico y seguridad vial**. Antes de escribir código o documentación, lee este archivo y los documentos rectores.

## 1. Estado actual

- **Fase:** documentación y definición completadas; implementación no iniciada.
- **Próximo hito:** Etapa 1 — entorno Python + Z3 y prototipo de verificación.
- **Textos legales:** los aporta el usuario. No los descargues, no los inventes y no los sustituyas por paráfrasis.
- **Corpus previsto:** RDL 6/2015, RD 1428/2003, Ley 39/2015, RD 320/1994, RD 818/2009 y ARCI.

## 2. Lectura obligatoria, en este orden

1. [`docs/10-objetivo-principal-y-prioridades.md`](docs/10-objetivo-principal-y-prioridades.md) — documento rector: finalidad, prioridades y jerarquía.
2. [`docs/11-adenda-1-corpus-ampliado.md`](docs/11-adenda-1-corpus-ampliado.md) — corpus ampliado, módulos G–I, ARCI y temporalidad.
3. [`docs/12-registro-jerarquia-rango-competencia.md`](docs/12-registro-jerarquia-rango-competencia.md) — registro de rango y competencia.
4. [`docs/13-jerarquia-normativa-espanola.md`](docs/13-jerarquia-normativa-espanola.md) — fundamentos de jerarquía.
5. [`docs/00-vision-y-alcance.md`](docs/00-vision-y-alcance.md) — alcance y límites.
6. [`docs/01-arquitectura.md`](docs/01-arquitectura.md) — capas, stack y estructura.
7. [`docs/03-modelo-formal.md`](docs/03-modelo-formal.md) — representación de disposiciones e infracciones.
8. [`docs/04-motores-de-verificacion.md`](docs/04-motores-de-verificacion.md) — qué se comprueba y cómo.
9. [`docs/07-plan-de-ejecucion.md`](docs/07-plan-de-ejecucion.md) — orden de construcción y puertas.
10. [`docs/06-rigor-y-trazabilidad.md`](docs/06-rigor-y-trazabilidad.md) y [`docs/09-instrucciones-agente.md`](docs/09-instrucciones-agente.md) — reglas de trabajo.

## 3. Invariantes que no se negocian

1. **No inventar texto jurídico.** Si falta, usa `[texto pendiente de aportación/verificación contra BOE]`.
2. **Trazabilidad completa.** Texto → interpretación → formalización → resultado → validación humana.
3. **No declarar invalidez, nulidad ni derogación.** Los resultados son alertas de revisión.
4. **Jerarquía desde el inicio.** Se modela y se analiza desde la primera fase, pero no se usa para ocultar una incompatibilidad ni para declarar invalidez.
5. **Cinco categorías de conflicto:** `C1` contradicción directa, `C2` condicionada, `C3` posible, `C4` diferencia no contradictoria, `C5` prevalencia identificada. No las colapses en «conflicto sí/no».
6. **ARCI no es norma.** No le atribuyas rango ni la uses como fundamento autónomo. Cada código debe remitir a un precepto vigente.
7. **Dos fechas.** Distingue siempre fecha de corte del ordenamiento y fecha de comisión de los hechos.
8. **No concluir por similitud textual.** La redundancia se demuestra comparando consecuencias, no redacciones.
9. **No resolver por parejas.** El análisis es global, con perfiles, contribución y consultas incrementales.
10. **Hipótesis explícitas.** Toda interpretación necesaria se registra con identificador y estado.
11. **Resultados `unknown`.** No los presentes como `sat` ni como `unsat`.
12. **La IA propone; el humano valida.** Ninguna propuesta entra directamente en la base formal.

## 4. Flujo de trabajo

```text
1. Leer el requisito y su criterio de aceptación.
2. Comprobar si depende de un texto legal aún no aportado.
3. Escribir el test (positivo, negativo, límite) si hay código.
4. Implementar lo mínimo que lo satisface.
5. Ejecutar tests, lint y validaciones de esquema.
6. Actualizar documentación y estado (docs/07).
7. Commit con mensaje descriptivo.
```

Sin test no está implementado. Sin documentación no está terminado.

## 5. Comandos previstos

Aún no existen scripts ejecutables. Cuando se cree el entorno, los comandos de referencia serán:

```bash
python -m pytest
ruff check .
mypy src
python -m auditoria.cli check --corpus corpus/piloto
python -m auditoria.cli analyze --corpus corpus/piloto --date 2026-01-01
python -m auditoria.cli analyze --corpus corpus/piloto --facts-date 2025-06-15
```

No inventes que existen: si no están implementados, dilo.

## 6. Estructura y responsabilidades

| Ruta | Contenido | Regla |
|---|---|---|
| `docs/` | Documentación y ADR | Mantener coherencia con 10 y 11 |
| `corpus/normalized/` | Normas estructuradas | No editar a mano; regenerar |
| `corpus/arci/` | Codificación administrativa | Nunca tratarla como norma |
| `formalizaciones/` | Disposiciones e infracciones | YAML validado y versionado |
| `src/auditoria/` | Código Python | Capas separadas |
| `tests/` | Pruebas | Positivo, negativo y límite |
| `informes/` | Salidas | Generadas; no fuente de verdad |

## 7. Reglas de código

- Python tipado; `mypy` sin errores en el núcleo.
- Dominio en español (`supuesto`, `modalidad`, `deontico`); infraestructura puede usar inglés.
- Funciones puras para traducción; efectos en CLI e interfaz.
- Sin estado global mutable del solver.
- Errores explícitos; prohibido `except: pass`.
- Tests deterministas y sin red en unitarios.
- No añadir dependencias pesadas sin ADR.

## 8. Reglas de datos

- YAML para artefactos editables; JSON para salidas canónicas.
- Fechas ISO 8601.
- Identificadores según `docs/03-modelo-formal.md`.
- Todo registro incluye `estado_revision` y `trazabilidad`.
- Los cambios de vocabulario suben versión.
- Una formalización validada no se sobrescribe: se versiona.

## 9. Commits y ramas

- **Etapa 0 (documentación):** commits directos sobre la rama principal. No se usa Git Flow en esta fase.
- **Desde la Etapa 1:** Git Flow (`main`, `develop`, `feature/*`, `release/*`, `hotfix/*`) según [`docs/14-flujo-git-flow.md`](docs/14-flujo-git-flow.md).
- Prefijos: `docs:`, `feat:`, `fix:`, `test:`, `refactor:`, `chore:`.
- Un commit = un cambio coherente.
- Antes de commitear: tests, lint, esquemas y enlaces.
- Commits regulares; no un único commit final.

## 10. Cuándo detenerse y preguntar

- El texto jurídico es ambiguo y la elección cambia el resultado.
- Se necesita un predicado, sort, axioma o relación nueva.
- Hay que decidir una prevalencia, supletoriedad o excepción.
- Se propone cambiar el esquema o la semántica de un motor.
- Un `unknown` o un falso positivo no tiene explicación.
- Se pretende ampliar el corpus o el alcance.
- La instrucción choca con los invariantes de §3.

## 11. Prohibiciones absolutas

1. Declarar invalidez, nulidad o derogación.
2. Inventar o descargar normas por iniciativa propia.
3. Presentar una propuesta de IA como resultado verificado.
4. Concluir redundancia por similitud textual.
5. Usar la ARCI como norma.
6. Ocultar una hipótesis para que el modelo cuadre.
7. Modificar una formalización validada sin versión.
8. Usar `unknown` como `sat`/`unsat`.
9. Publicar un informe sin `Q`, hipótesis y limitaciones.
10. Comparar disposiciones por parejas como estrategia principal.

## 12. Definición de «hecho»

- [ ] Requisito y criterio de aceptación cubiertos.
- [ ] Tests positivos, negativos y límite.
- [ ] Lint y tipado.
- [ ] Esquemas JSON/YAML validados.
- [ ] Enlaces de documentación correctos.
- [ ] Documentación y estado actualizados.
- [ ] Supuestos e hipótesis registrados.
- [ ] Trazabilidad texto → fórmula → resultado.
- [ ] Sin lenguaje de invalidez.
- [ ] Commit realizado.

## 13. Referencias

- [README](README.md)
- [Objetivo principal](docs/10-objetivo-principal-y-prioridades.md)
- [Adenda 1](docs/11-adenda-1-corpus-ampliado.md)
- [Plan de ejecución](docs/07-plan-de-ejecucion.md)
- [Flujo Git Flow](docs/14-flujo-git-flow.md)
- [Matriz de requisitos](docs/15-matriz-de-requisitos.md)
- [Instrucciones detalladas](docs/09-instrucciones-agente.md)
- [ADR](docs/adr/README.md)
