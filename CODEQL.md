# Integración de CodeQL (GitHub CodeQL)

Este documento describe cómo se integra GitHub CodeQL en el repositorio
**z3-rgc** (sistema de auditoría lógica y jurídica de normativa de tráfico,
escrito en Python con Z3).

## 1. Qué lenguajes cubre

El workflow analiza:

- `python` — código de la aplicación y sus pruebas.
- `actions` — workflows de GitHub Actions, incluida esta configuración de CI.

La matriz separa los lenguajes para que cada análisis use su propia categoría y
evita preparar Python cuando se analiza únicamente un workflow.

## 2. Cómo se ejecuta en CI

El archivo `.github/workflows/codeql-analysis.yml` define un job `analyze`
que se dispara en:

- `push` a `main`, `develop` y `feature/**`
- `pull_request` cuyo destino sea `main` o `develop`
- `schedule` semanal (lunes 07:25 UTC)

Pasos del job:

1. **Checkout** del repositorio (`actions/checkout@v4`).
2. Para Python, **setup de Python 3.12** (`actions/setup-python@v5`) e
   instalación de dependencias de ejecución (`python -m pip install -e .`).
   No se instalan extras de desarrollo, que CodeQL no necesita.
3. **Inicialización** (`github/codeql-action/init@v4`) para el lenguaje de la
   matriz, con el fichero de configuración de ese lenguaje
   (`.github/codeql/python-config.yml` o `.github/codeql/actions-config.yml`).
   Ambos desactivan las consultas por defecto (`disable-default-queries: true`)
   y ejecutan únicamente una suite local `*extended.qls` que importa, del pack
   oficial del lenguaje, `security-extended` y `code-quality-extended`:
4. **Análisis y subida de resultados** (`github/codeql-action/analyze@v4`).
   Python y GitHub Actions son lenguajes interpretados/de configuración y no
   requieren un paso de compilación.

| Lenguaje | Suite local | Sets importados |
|---|---|---|
| `python` | `.github/codeql/python-extended.qls` | `python-security-extended` + `python-code-quality-extended` (`codeql/python-queries`) |
| `actions` | `.github/codeql/actions-extended.qls` | `actions-security-extended` + `actions-code-quality-extended` (`codeql/actions-queries`) |

No se usa ninguna consulta experimental (`security-experimental` ni rutas
`experimental/`, que los selectores de `security-extended` ya excluyen) ni el
alias `security-and-quality`. Este último, en Python, combinaba
`security-extended` con una lista *congelada* de consultas de calidad; la suite
local lo sustituye por el selector mantenido `code-quality-extended`
(precision `high`/`very-high`/`medium`), por lo que pueden aparecer alertas de
calidad adicionales de confianza media o baja, que deben revisarse y
triagerse.

El permiso del job se limita a lectura del código/Actions y escritura de
resultados de seguridad.

Los resultados se suben como alertas de seguridad (SARIF) y se pueden revisar
desde la interfaz de GitHub en *Security → Code scanning*.

## 3. Cómo ejecutarlo localmente (si se dispone de la CodeQL CLI)

Si tienes instalada la CLI de CodeQL, puedes reproducir el análisis localmente:

```bash
# 1. Preparar las dependencias de Python y crear las bases sin comando de build.
python -m pip install -e .
codeql database create codeql-python-db --language=python --source-root=.
codeql database create codeql-actions-db --language=actions --source-root=.

# 2. Ejecutar las mismas suites locales que usa el workflow en GitHub
#    (security-extended + code-quality-extended, sin experimental).
codeql database analyze codeql-python-db \
  ./.github/codeql/python-extended.qls \
  --format=sarif-latest \
  --output=codeql-python-results.sarif \
  --download
codeql database analyze codeql-actions-db \
  ./.github/codeql/actions-extended.qls \
  --format=sarif-latest \
  --output=codeql-actions-results.sarif \
  --download
```

Carpetas generadas localmente (ignoradas por `.gitignore`):
- `codeql-python-db/` y `codeql-actions-db/` — bases de datos.
- `codeql-python-results.sarif` y `codeql-actions-results.sarif` — resultados.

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
- `codeql-db/`, `codeql-python-db/` y `codeql-actions-db/`
- Los ficheros `codeql-*-results.sarif`

Estas carpetas nunca se commitean; son artefactos de CI o de ejecución local.

## 6. Referencias

- [GitHub CodeQL docs — preparar código para análisis](https://docs.github.com/en/code-security/tutorials/customize-code-scanning/prepare-code-for-analysis)
- [GitHub CodeQL docs — opciones del workflow](https://docs.github.com/en/code-security/reference/code-scanning/workflow-configuration-options)
- [GitHub CodeQL docs — query suites](https://docs.github.com/en/code-security/concepts/code-scanning/codeql/codeql-query-suites)
- [GitHub CodeQL docs — crear query suites](https://docs.github.com/en/code-security/tutorials/customize-code-scanning/create-query-suites)
- [GitHub CodeQL docs — configuración avanzada y fichero de configuración](https://docs.github.com/en/code-security/how-tos/scan-code-for-vulnerabilities/configure-code-scanning/customizing-your-advanced-setup-for-code-scanning)
- [GitHub CodeQL docs — Actions queries](https://docs.github.com/en/code-security/reference/code-scanning/codeql/codeql-queries/actions-built-in-queries)
- [github/codeql-action](https://github.com/github/codeql-action)
- [CodeQL queries para Python](https://github.com/github/codeql/tree/main/python/ql/src)
- [CodeQL queries para GitHub Actions](https://github.com/github/codeql/tree/main/actions/ql/src)
