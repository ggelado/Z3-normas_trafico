# 14 · Flujo de trabajo con Git Flow

Este documento fija el modelo de ramas, versionado y publicación del proyecto. Se aplica tanto al código como a la documentación, los esquemas y las formalizaciones.

> **Vigencia:** este flujo **no se aplica durante la Etapa 0** (documentación inicial). En esta fase se trabaja y se commitea directamente sobre la rama principal. Git Flow se activa al inicio de la **Etapa 1**, cuando empieza el código y el prototipo.

> **Regla maestra (a partir de la Etapa 1):** `main` solo contiene versiones publicadas y estables. `develop` integra el trabajo terminado. Ningún cambio llega a `main` sin pasar por `develop` y por una release.

## 1. Ramas permanentes

| Rama | Función | Regla |
|---|---|---|
| `main` | Versiones publicadas y estables | Solo recibe merges de `release/*` y `hotfix/*`; cada merge se etiqueta |
| `develop` | Integración del trabajo terminado | Debe estar siempre verde; recibe `feature/*` y merges de `release/*` y `hotfix/*` |

## 2. Ramas temporales

| Rama | Nace de | Vuelve a | Uso |
|---|---|---|---|
| `feature/<tema>` | `develop` | `develop` | Nueva funcionalidad, documento, esquema o motor |
| `release/<version>` | `develop` | `main` y `develop` | Congelación, correcciones finales y publicación |
| `hotfix/<tema>` | `main` | `main` y `develop` | Corrección urgente sobre una versión publicada |
| `support/<version>` | `main` | — | Mantenimiento de versiones antiguas, si llega a haberlas |

Convenciones de nombre:

- Minúsculas, guiones y sin espacios: `feature/modelo-infracciones`.
- Un tema por rama; no se mezclan cambios no relacionados.
- Las ramas temporales se eliminan tras el merge.

```mermaid
gitGraph
    commit id: "v0.1.0"
    branch develop
    checkout develop
    commit id: "integración"
    branch feature/modelo
    checkout feature/modelo
    commit id: "modelo"
    commit id: "tests"
    checkout develop
    merge feature/modelo
    branch release/0.2.0
    checkout release/0.2.0
    commit id: "correcciones"
    checkout main
    merge release/0.2.0 tag: "v0.2.0"
    checkout develop
    merge release/0.2.0
```

## 3. Ciclo de una feature

```text
1. Actualizar develop:        git checkout develop && git pull
2. Crear la rama:             git checkout -b feature/<tema>
3. Trabajar con commits pequeños y descriptivos.
4. Ejecutar tests, lint, esquemas y enlaces.
5. Actualizar documentación y estado (docs/07).
6. Integrar sin fast-forward: git checkout develop
                              git merge --no-ff feature/<tema>
7. Eliminar la rama:          git branch -d feature/<tema>
```

Reglas:

- No se hace `push` directo a `main`.
- No se integra una feature con tests rojos, esquemas inválidos o enlaces rotos.
- Si la feature afecta a una decisión estructural, incluye su ADR.
- Si la feature cambia el vocabulario o el esquema, sube la versión correspondiente.

## 4. Ciclo de una release

```text
1. Crear desde develop:       git checkout -b release/<version> develop
2. Congelar funcionalidad; solo correcciones, documentación y metadatos.
3. Validar todo el conjunto:  tests, lint, esquemas, enlaces, informe de estado.
4. Integrar en main:          git checkout main
                              git merge --no-ff release/<version>
                              git tag -a v<version> -m "Versión <version>"
5. Integrar en develop:       git checkout develop
                              git merge --no-ff release/<version>
6. Eliminar la rama:          git branch -d release/<version>
```

Una release no introduce funcionalidad nueva. Si aparece un cambio de alcance, vuelve a `develop` como feature.

## 5. Ciclo de un hotfix

```text
1. Crear desde main:          git checkout -b hotfix/<tema> main
2. Corregir y probar.
3. Integrar en main:          git checkout main
                              git merge --no-ff hotfix/<tema>
                              git tag -a v<version> -m "Versión <version>"
4. Integrar en develop:       git checkout develop
                              git merge --no-ff hotfix/<tema>
5. Eliminar la rama.
```

El hotfix incrementa el segmento `PATCH` (o `MINOR` si la corrección cambia comportamiento documentado).

## 6. Versionado

Se usa versionado semántico `MAJOR.MINOR.PATCH`:

| Segmento | Cuándo sube |
|---|---|
| `MAJOR` | Cambio incompatible de esquema, vocabulario o semántica de un motor |
| `MINOR` | Nueva funcionalidad, documento, motor o módulo compatible |
| `PATCH` | Corrección compatible, errata, enlace o ajuste de redacción |

Reglas adicionales:

- El vocabulario tiene su propia versión semántica, independiente de la aplicación.
- Las formalizaciones validadas se versionan por fecha (`@YYYY-MM-DD`) y no se sobrescriben.
- Los tags son anotados: `v0.1.0`, `v0.2.0`, `v1.0.0`.
- Una versión publicada no se mueve; cualquier cambio genera una versión nueva.

## 7. Commits

- Prefijos: `feat:`, `fix:`, `docs:`, `test:`, `refactor:`, `chore:`.
- Mensaje en imperativo y en una línea; el cuerpo explica el porqué si hace falta.
- Un commit = un cambio coherente.
- Referencia el ADR, el motor o la etapa cuando corresponda.
- No se commitean artefactos generados (`informes/`, cachés, entornos virtuales).

## 8. Relación con las etapas

| Etapa | Rama de trabajo | Integración |
|---|---|---|
| 0 · Documentación | Rama principal (sin Git Flow) | Commit directo |
| 1 · Entorno y prototipo | `feature/prototipo-*` | `develop` |
| 2 · Corpus | `feature/corpus-*` | `develop` |
| 3 · Esquema y vocabulario | `feature/modelo-*` | `develop` |
| 4 · Piloto | `feature/piloto-*` | `develop` |
| 5 · Motores | `feature/motor-<letra>` | `develop` |
| 6 · Análisis global | `feature/pipeline` | `develop` |
| 7 · Evaluación | `feature/evaluacion` | `develop` |
| 8 · Corpus completo | `feature/corpus-completo` | `develop` |
| 9 · Prolog y Lean | `feature/valoracion-*` | `develop` |

Las puertas G1–G5 se superan sobre `develop`; la publicación estable se hace con una release.

## 9. Validaciones por rama

Antes de integrar en `develop`:

```bash
python -m pytest
ruff check .
mypy src
python scripts/validar_esquemas.py
python scripts/validar_enlaces.py
```

Mientras esos scripts no existan, se usan las comprobaciones documentadas en [`docs/AGENTS.md`](./AGENTS.md) y en [`07 · Plan`](./07-plan-de-ejecucion.md). No se inventa que existen.

## 10. Puesta en marcha (inicio de la Etapa 1)

Mientras dure la Etapa 0, el repositorio mantiene una única rama de trabajo y los commits de documentación se hacen directamente sobre ella. No se crean ramas `feature/*` ni `develop` todavía.

Al cerrar la Etapa 0 y comenzar la Etapa 1:

```bash
git branch -m master main          # rama estable
git checkout -b develop main       # rama de integración
git checkout -b feature/entorno-z3 develop
```

A partir de ese momento:

- `main` queda en la última versión publicada;
- `develop` recibe las features;
- ninguna rama temporal se publica como estable.

La Etapa 0 no genera release ni tag: su cierre se marca con el último commit de documentación y la puerta G1 se abre al terminar el prototipo.

## 11. Reglas de protección (cuando exista remoto)

- `main` y `develop` protegidas: sin push directo.
- Merge mediante pull request con revisión.
- Obligatorio: tests, lint, esquemas y enlaces.
- Prohibido el merge con historial lineal forzado; se usa `--no-ff` para conservar la trazabilidad de las ramas.
- Los tags solo se crean desde `main`.
- CodeQL analiza Python y los workflows de GitHub Actions en los `push` a
  `main`, `develop` y `feature/**`, en los PR cuyo destino sea `main` o
  `develop`, y semanalmente (ver `.github/workflows/codeql-analysis.yml`).
  Usa la suite `security-and-quality`; los resultados aparecen como alertas
  en *Security → Code scanning* de GitHub.


## 12. Relación con el resto de la documentación

- [07 · Plan de ejecución](./07-plan-de-ejecucion.md): etapas y puertas.
- [09 · Instrucciones para la IA](./09-instrucciones-agente.md): método de trabajo.
- [`AGENTS.md`](../AGENTS.md): reglas para agentes.
- [`docs/AGENTS.md`](./AGENTS.md): reglas de documentación.
