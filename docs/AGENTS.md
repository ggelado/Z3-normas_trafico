# AGENTS.md · Documentación

Instrucciones específicas para editar el conjunto documental de `docs/`.

## 1. Jerarquía documental

1. [`10-objetivo-principal-y-prioridades.md`](./10-objetivo-principal-y-prioridades.md) — documento rector.
2. [`11-adenda-1-corpus-ampliado.md`](./11-adenda-1-corpus-ampliado.md) — alcance del corpus y módulos.
3. `00`–`09` — desarrollo operativo.
4. `adr/` — decisiones y su motivación.

Si un documento de `00`–`09` contradice `10` u `11`, se corrige el primero y se deja constancia en el commit. No se crean reglas paralelas.

## 2. Coherencia obligatoria

Antes de terminar un cambio, comprueba:

- La [matriz de requisitos](./15-matriz-de-requisitos.md) sigue siendo cierta.
- El número y nombre de los motores coincide en `00`, `02`, `04`, `05`, `07` y `11`.
- Las referencias a «seis motores» o «A–F» no han quedado obsoletas.
- La jerarquía se describe siempre como análisis desde el inicio, sin silenciar conflictos.
- La ARCI aparece siempre como codificación administrativa no normativa.
- Las dos fechas (corte y hechos) aparecen donde corresponda.
- Las cinco categorías `C1`–`C5` se mantienen.
- Los enlaces relativos resuelven.
- El índice del `README.md` incluye los documentos nuevos.

## 3. Convenciones de redacción

- Español de España, registro técnico claro.
- Distinguir «norma», «disposición», «infracción», «sanción», «código ARCI» y «relación».
- No usar «invalidez», «nulidad» o «derogación» como conclusión del sistema.
- No afirmar hechos jurídicos sin fuente o marcador de pendiente.
- Las tablas resumen; el texto explica la decisión.
- Los ejemplos legales deben ser sintéticos y estar marcados como tales.

## 4. Encoding y saltos de línea

Todos los archivos del repositorio (YAML, JSON, Python, Markdown) deben usar:

- **UTF-8** sin BOM (sin byte order mark). Nunca usar UTF-16, Latin-1 u otros.
- **LF** como salto de línea (`\n`), nunca CRLF (`\r\n`). Configurar `core.autocrlf false` en git.

Esto evita errores de parseo en los JSON entregados por subagentes y en los YAML del corpus. Cuando un JSON traiga BOM, leerlo con `utf-8-sig` y guardarlo sin BOM.

## 4. Estructura de un documento

1. Título `NN · Tema`.
2. Objetivo o resumen.
3. Desarrollo con secciones numeradas.
4. Referencias a documentos relacionados.
5. Si introduce una decisión estructural, enlaza el ADR.

## 5. ADR

- Un ADR por decisión estructural.
- Estados: `Propuesto`, `Aceptado`, `Rechazado`, `Sustituido por ADR-YYYY`.
- Incluye contexto, decisión, alternativas, consecuencias y criterios de revisión.
- Actualiza el índice `adr/README.md`.

## 6. Reglas de formalización lógica formal (Z3)

- Está terminantemente prohibido usar scripts con palabras clave para formalizar disposiciones (detección de "prohíbe" → `prohibicion`, "velocidad" → `pred: velocidad_maxima`, etc.).
- Cada disposición debe formalizarse leyendo su `texto_original` completo y analizando su significado jurídico real.
- Se deben crear predicados específicos del dominio de tráfico y fórmulas lógicas compuestas (`and`, `or`, `not`) que representen condiciones, excepciones y consecuencias.
- **Atributos numéricos:** los valores numéricos (tasas de alcohol 0.50/0.25/0.30/0.15 g/l, velocidades 120/90/100/80/60/45/30 km/h, edades 12/14/16/18 años, distancias 50 m/1,5 m/100 m, masas 3.500 kg/750 kg) deben ir como argumentos numéricos independientes del predicado, NO como texto dentro de un string. Ejemplo: `{"pred": "tasa_alcohol_sangre", "args": ["conductor_1", 0.60]}` en lugar de `{"pred": "tasa_alcohol", "args": ["0.60 g/l"]}`. Esto permite que Z3 detecte contradicciones cuantitativas.
- **Matrices del lenguaje castellano:** conservar los matices del español jurídico sin simplificarlos. Cada apartado es una formalización separada; las excepciones ("salvo que", "excepto cuando") se modelan con `not`; las alternativas ("o bien... o bien...") con `or`; las condiciones temporales/espaciales ("cuando exista señalización", "fuera de poblado") como predicados independientes.
- Toda formalización queda en `estado_revision: "propuesta_ia"` pendiente de validación humana.
- Ver detalles completos en [16 · Reglas de formalización lógica Z3](./16-reglas-formalizacion-logica-z3.md).

## 6. Validación antes de commitear

```bash
# JSON
python -c "import json; [json.load(open(p, encoding='utf-8')) for p in ['docs/esquema/norma.schema.json','docs/esquema/disposicion.schema.json','docs/esquema/infraccion.schema.json']]"

# YAML
python -c "import yaml; [list(yaml.safe_load_all(open(p, encoding='utf-8'))) for p in ['docs/plantillas/plantilla-norma.yaml','docs/plantillas/plantilla-disposicion.yaml','docs/plantillas/plantilla-infraccion.yaml']]"

# Validación de ejemplos contra esquema (jsonschema)
python -c "import json,yaml,jsonschema; pares=[('norma','norma'),('disposicion','disposicion'),('infraccion','infraccion')]; [jsonschema.validate(d, json.load(open(f'docs/esquema/{s}.schema.json', encoding='utf-8'))) for s,_ in pares for d in yaml.safe_load_all(open(f'docs/plantillas/ejemplo-{s}.yaml', encoding='utf-8')) if d]"

# Enlaces relativos (script local o herramienta equivalente)
```

Cuando exista un script de validación en el repositorio, úsalo en lugar de comandos ad hoc.

## 7. Commits de documentación

- Prefijo `docs:` o `docs(adr):`.
- Un commit por bloque coherente.
- Mensaje en imperativo.
- No mezclar cambios de código y documentación salvo que sean inseparables.
- En la Etapa 0 se commitea directamente sobre la rama principal; Git Flow se activa en la Etapa 1 ([14 · Git Flow](./14-flujo-git-flow.md)).
