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

## 6. Validación antes de commitear

```bash
# JSON
python -c "import json; json.load(open('docs/esquema/disposicion.schema.json', encoding='utf-8'))"

# YAML
python -c "import yaml; list(yaml.safe_load_all(open('docs/plantillas/plantilla-disposicion.yaml', encoding='utf-8')))"

# Enlaces relativos (script local o herramienta equivalente)
```

Cuando exista un script de validación en el repositorio, úsalo en lugar de comandos ad hoc.

## 7. Commits de documentación

- Prefijo `docs:` o `docs(adr):`.
- Un commit por bloque coherente.
- Mensaje en imperativo.
- No mezclar cambios de código y documentación salvo que sean inseparables.
- En la Etapa 0 se commitea directamente sobre la rama principal; Git Flow se activa en la Etapa 1 ([14 · Git Flow](./14-flujo-git-flow.md)).
