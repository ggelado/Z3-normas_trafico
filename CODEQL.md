# Integración de CodeQL (GitHub CodeQL)

Este documento describe cómo se integra GitHub CodeQL en el repositorio
**z3-rgc** (sistema de auditoría lógica y jurídica de normativa de tráfico,
escrito en Python con Z3).

## 1. Qué lenguajes cubre

El workflow de CI (`codeql-analysis.yml`) está configurado para analizar
únicamente el lenguaje **Python**, que es el único lenguaje de implementación
del proyecto. No se analizan otros lenguajes porque no forman parte del stack
técnico.

Matriz del workflow:
- `python` — código bajo `src/auditoria/` y pruebas bajo `tests/`.

## 2. Cómo se ejecuta en CI

El archivo `.github/workflows/codeql-analysis.yml` define un job `analyze`
que se dispara en:

- `push` a `main`, `develop` y `feature/**`
- `pull_request` a `main`, `develop` y `feature/**`
- `schedule` semanal (lunes 07:25 UTC)

Pasos del job:

1. **Checkout** del repositorio (`actions/checkout@v4`).
2. **Setup Python** 3.12 (`actions/setup-python@v5`).
3. **Instalación de dependencias**: `pip install -e ".[dev]"` (incluye
   `z3-solver`, `pydantic`, `PyYAML`, `jsonschema`, `pytest`, `ruff`, `mypy`).
4. **Inicialización de CodeQL** (`github/codeql-action/init@v4`) con el
   lenguaje `python`.
5. **Build del proyecto**: `pip install -e "."` (instalación editable, suficiente
   para que CodeQL resuelva los imports de `src/auditoria`).
6. **Análisis y subida de resultados** (`github/codeql-action/analyze@v4`),
   que publica las alertas en la pestaña **Security** del repositorio GitHub.

Los resultados se suben como alertas de seguridad (SARIF) y se pueden revisar
desde la interfaz de GitHub en *Security → Code scanning*.

## 3. Cómo ejecutarlo localmente (si se dispone de la CodeQL CLI)

Si tienes instalada la CLI de CodeQL, puedes reproducir el análisis localmente:

```bash
# 1. Crear la base de datos de CodeQL para Python
codeql database create codeql-db \
  --language=python \
  --source-root=. \
  --command="pip install -e ."

# 2. Ejecutar el análisis
codeql database analyze codeql-db \
  python:codeql-suites/python-code-scanning.qls \
  --format=sarif-latest \
  --output=codeql-results.sarif

# 3. (Opcional) Subir los resultados a GitHub Security
gh api \
  -X PUT \
  -H "Accept: application/vnd.github+json" \
  /repos/{owner}/{repo}/code-scanning/sarifs \
  -f sarif=@codeql-results.sarif
```

Carpetas generadas localmente (ignoradas por `.gitignore`):
- `codeql-db/` — base de datos de CodeQL.
- `codeql-results.sarif` — resultados del análisis en formato SARIF.

> **Nota:** Este repositorio no descarga ni ejecuta la CLI de CodeQL en el
> entorno de desarrollo. El análisis se realiza exclusivamente en GitHub
> Actions mediante las acciones oficiales `github/codeql-action/*`.

## 4. Cómo interpretar los resultados

CodeQL emite alertas clasificadas por severidad (error, warning, note, etc.)
y por categoría de consulta (por ejemplo: inyección SQL, uso de funciones
peligrosas, exposición de secretos, etc.).

Cada alerta incluye:
- Ruta y número de línea del archivo afectado.
- Descripción del problema y consulta CodeQL que lo detectó.
- Nivel de severidad.
- Estado (abierta, cerrada, descartada, etc.).

Las alertas de CodeQL son **indicadores de revisión**, no declaraciones
automáticas de defecto. Deben ser evaluadas por el equipo de desarrollo antes
de decidir si requieren corrección.

## 5. Carpetas ignoradas

El archivo `.gitignore` ignora las carpetas generadas por CodeQL:

- `.codeql/`
- `codeql-db/`

Estas carpetas nunca se commitean; son artefactos de CI o de ejecución local.

## 6. Referencias

- [GitHub CodeQL docs — Python](https://docs.github.com/en/code-security/code-scanning/automatically-scanning-your-code-for-vulnerabilities-and-errors/configuring-code-scanning#configuring-codeql-analysis-for-a-compiled-language)
- [github/codeql-action](https://github.com/github/codeql-action)
- [CodeQL queries para Python](https://github.com/github/codeql/tree/main/python/ql/src)
