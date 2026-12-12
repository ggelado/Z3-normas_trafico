# 00 · Diagnóstico: qué está mal en la formalización actual

Análisis de los 508 archivos de `corpus/real/rd-1428-2003/disposiciones/` (rama `feature/formalizar-rgc-z3`, commit `3bf7cb7`) y del código de `src/auditoria/`. Cifras obtenidas con scripts sobre el propio corpus.

## Resumen en una frase

El corpus describe cada artículo con predicados que son **frases enteras y únicas**. Z3 solo puede relacionar disposiciones si comparten átomos, así que, tal como está, el sistema **no puede encontrar ninguna contradicción ni redundancia real**: no es que no las haya, es que no puede verlas.

## Problemas, por gravedad

### P1 · No hay vocabulario compartido (crítico)

| Medida | Valor |
|---|---|
| Predicados distintos | 1.467 |
| Usados en un único archivo | 1.365 (93 %) |
| Predicados del corpus que están en `predicados-comunes.yaml` | 3 de 1.467 |
| Archivos que usan solo predicados del catálogo | 0 |
| Ocurrencias de predicado con conector lógico en el nombre (`_y_`, `_o_`, `_si_`…) | 371 de 1.790 |
| Ocurrencias con negación en el nombre (`no_…`, `_no_`) | 112 |
| Nombres con tilde o ñ (`vía`, `señal`) | 53 |

Ejemplo: `conductor_no_penetrar_interseccion_si_quedar_detenido_obstruir` es literalmente el ejemplo de «MAL» de `docs/metodologia-formalizacion-z3.md`, y está en `a59.yaml`.

**Causa:** el catálogo (`docs/predicados-comunes.yaml`, 65 predicados) se creó después y nunca se aplicó; no hay nada que obligue a usarlo (ver P3).
**Solución:** vocabulario cerrado y versionado (`vocabulario/rgc.yaml`) + linter. Ver guía 02.

### P2 · Los predicados no son hechos, son frases

Un predicado debería ser un hecho comprobable (`esta_en(v, i)`). El corpus tiene predicados como `tener_especial_cuidado_ocupar_carril_contiguo_o_contrario_guardar_anchura_seguridad_1_5_metros_o_cambio_completo_carril_y_reducir_velocidad_20_km_h_fuera_de_poblado` (167 nombres superan los 60 caracteres). Una frase así no se puede comparar con otra ni descomponer.
**Solución:** un hecho por predicado, máximo 5 palabras, sin conectores. Las condiciones compuestas se escriben con `and`/`or`/`not`.

### P3 · La validación de vocabulario no valida nada

`vocabulario_desde_corpus()` construye el «vocabulario» **a partir del propio corpus**; `validar_formula()` lo compara con sí mismo y siempre aprueba. Cualquier predicado inventado pasa.
**Solución:** el vocabulario es un archivo de entrada fijo; el corpus se ajusta a él (no al revés). El linter nuevo rechaza cualquier símbolo no declarado.

### P4 · Los números son texto opaco para Z3

Tres patrones en el corpus, todos inservibles para razonar:
- el valor dentro del nombre: `vehiculo_velocidad_superior_40_kmh`, `velocidad_no_excede_50_kmh`;
- el valor como argumento de un predicado booleano: `velocidad_maxima_kmh(vehiculo, 80)` (23 argumentos numéricos sueltos);
- ni siquiera se codifica: el art. 48 (`art-48-velocidades-maximas.yaml`) dice `respetar_velocidad_maxima` y los 120/90/100 km/h solo están en una hipótesis en prosa.

Z3 no puede deducir que 130 > 120 con átomos booleanos. 42 disposiciones tienen magnitudes en su texto.
**Solución:** funciones numéricas con unidad (`velocidad(v)`) y nodo `cmp` (`velocidad(v) <= 120`). Implementado en `Formula` y en `formula_a_z3`. Ver guía 01 §4.

### P5 · Acciones: 335 cadenas libres, 110 son «ninguna»

El motor A compara `modalidad:accion` por cadena. Con 335 acciones distintas (y 26 `cumplir_obligacion`, 6 `cumplir_prohibicion`, `ejercer_permiso`…), dos normas sobre lo mismo rara vez coinciden, y las genéricas (`cumplir_obligacion`) producen coincidencias falsas.
**Solución:** lista cerrada de acciones con firma (`penetrar_en(Conductor, Lugar)`); `cumplir_*`/`ejercer_*` prohibidos.

### P6 · Artículos duplicados a dos granularidades

64 artículos están formalizados **a la vez** entero (`a59.yaml`) y por apartados (`a59-ap1.yaml`…) con predicados distintos. Cada regla se cuenta dos veces y las dos versiones pueden discrepar. Ejemplo: `a59.yaml` tiene `conductor_penetra_interseccion` y `a59-ap1.yaml`, `penetra_en_interseccion_o_paso_peatones_ciclistas`.
**Solución:** una unidad de formalización = un apartado (o grupo de párrafos). El linter exige cobertura completa de párrafos sin duplicados exactos.

### P7 · Estructura lógica mal mapeada

- **Hechos en vez de contexto.** En `a59-ap1.yaml`, `supuesto` es la propia acción (`penetra_en_interseccion…`) y la `consecuencia` es otro predicado (`no_penetrar_en_interseccion_o_paso`): la obligación se formula como un hecho más, sin distinguir *cuándo* aplica de *qué* se manda.
- **Condición invertida.** Ese mismo archivo pone `goce_de_prioridad_de_paso` como «Condición 1». El texto dice «**Aun cuando** goce de prioridad…»: tener prioridad no exime. Como condición, la prohibición solo aplicaría a quien *tiene* prioridad, y no a quien no la tiene, al revés de lo que el artículo pretende.
- **Las excepciones van en el nombre.** `no_entabla_competicion_velocidad`, `salvo_…` dentro del predicado; el motor no las ve como excepción.
- **`condiciones` vacío en 196 de 508 archivos y `excepciones: []` casi siempre**, aunque muchos textos contienen «salvo» o «excepto».

### P8 · Los datos no validan contra el modelo del propio repo

206 de 508 YAML (41 %) fallan `Disposicion.model_validate`. Causas (pueden solaparse):
`condiciones` con campos extra (212), `hash_texto` inválido (190; 162 con `sha256:pendiente` o ausente), `norma.rango: real_decreto` (171, el literal admitido es `reglamento`), falta `version` (171), `sujeto` como cadena en vez de lista (171), `sujeto_tipo` no admitido (171), `estado_revision` no admitido (26).
**Solución:** los YAML canónicos ya no se escriben a mano: se **generan** (`autoria/generar.py`) a partir de un formato compacto, con `texto_original` copiado del BOE (nunca transcrito por la IA), hash SHA-256 real y `version`/`norma` correctos.

### P9 · Mundo cerrado implícito en los escenarios

`Formula.evaluar` da por falso todo hecho que no esté en el escenario. Así, `not esta_pavimentada(via)` es *verdadero* si el escenario no menciona la vía. Detectado en el piloto del art. 48: un turismo en autopista «incumple» además la regla de vías sin pavimentar. No es un bug: es una convención que hay que conocer.
**Solución:** los escenarios declaran todos los átomos relevantes (también los «positivos» de los que dependan negaciones). Guía 03.

### P10 · Z3 aporta poco hoy

`BaseFormal.solver` solo afirma literales deónticos `modalidad:accion` por escenario más axiomas de contrariedad (prohibición ⊥ obligación…). La guarda se evalúa en Python, fuera de Z3, y la clave de la acción ignora los argumentos. Consecuencias: (a) dos reglas sobre `circular_por(c, arcen)` y `circular_por(c, calzada)` chocan igual; (b) los límites numéricos no interactúan. No se ha modificado esto (está fuera del alcance de «formalizar bien los predicados»), pero hay que saberlo; ver guía 03 §5 para la mejora propuesta.

### P11 · Trazabilidad y versión

`valid_from` por defecto, sin la historia real de modificaciones: el BOE consolidado indica, por artículo, qué reales decretos lo modificaron y desde cuándo (p. ej. art. 48 modificado en 2006, 2018 y con efectos de 1-10-2026). El generador ahora lee esas notas (`modificada_por`) y fija `valid_from` en la última versión en vigor.

## Qué se ha hecho a raíz de este diagnóstico

| Problema | Entregable |
|---|---|
| P1, P2, P5 | `vocabulario/rgc.yaml` + `vocabulario/extensiones/` + `lint_vocab` |
| P3 | `src/auditoria/autoria/vocab.py`, `lint.py` |
| P4 | `Comparacion`/`cmp` en `modelo/formula.py` y `formal/base.py` |
| P6, P7 | formato compacto + reglas de cobertura en el linter |
| P8, P11 | `src/auditoria/autoria/generar.py` |
| P9, P10 | guía 03 |
| Todos | guías 01–03 y nueva formalización completa en `corpus/rgc/` |
