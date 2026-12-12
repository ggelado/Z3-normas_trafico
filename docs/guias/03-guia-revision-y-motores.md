# 03 · Revisión, escenarios y límites del motor

## 1. Qué comprueba el linter (`python -m auditoria.autoria.lint`)

| Código | Regla | Nivel |
|---|---|---|
| V | Vocabulario: nombres, sorts existentes, `def`, `unidad`, alias, predicado≠acción | error |
| F1 | Cada fórmula tiene exactamente un operador; `and`/`or` ≥ 2 | error |
| F2 | Predicado/acción/función existe, aridad correcta, sorts compatibles, enums válidos | error |
| F3 | Sin números como argumentos; `cmp.valor` numérico; unidades compatibles en `contra` | error |
| D1 | Modalidad válida; `consecuencia` = `accion` xor `estado`; `ninguna` exige `tipo_contenido` | error |
| D2 | `sujeto` es un sort; `relaciones` con tipo y destino válidos y con `nota` | error |
| D3 | **Cobertura**: todos los párrafos de la unidad cubiertos; ids únicos; sin duplicados exactos | error |
| H1 | Texto con «salvo/excepto» sin `excepciones` ni relación de prevalencia | aviso |
| H2 | Texto con magnitudes sin ningún `cmp` | aviso |
| H3 | Concepto indeterminado sin `hipotesis` | aviso |
| H4 | Variable declarada y no usada; falta `descripcion` | aviso |

Un archivo no se da por terminado con errores. Los avisos se resuelven o se justifican en `hipotesis`.

## 2. Pipeline

```
BOE (HTML)  →  corpus/rgc/fuente/unidades.json      (extracción; no se edita)
formalizacion/<unidad>.yaml  (compacto, a mano o por IA)
   ↓ lint  (vocabulario + estructura + cobertura)
   ↓ generar  → corpus/rgc/disposiciones/RGC-<unidad>-<id>.yaml  (canónico; validado con pydantic; NO se edita)
   ↓ motores A–I (necesitan z3 y un universo de escenarios)
```

## 3. Checklist de revisión humana (por disposición)

- [ ] ¿El `supuesto` describe la situación y la `consecuencia` solo el mandato?
- [ ] ¿La modalidad es la que dice el texto (deberá / no podrá / podrá / quedan exentos)?
- [ ] ¿Cada «salvo/excepto» está como excepción? ¿Cada «aun cuando» está **fuera** del supuesto?
- [ ] ¿Cada número del texto aparece en un `cmp` con la unidad correcta y el operador correcto (`<=` vs `<`)?
- [ ] ¿Los grupos («resto de…», listas con «y» / «o») tienen `and`/`or` correctos?
- [ ] ¿Las remisiones a otros artículos están en `relaciones`?
- [ ] ¿Las `hipotesis` recogen toda interpretación que el texto no fija?
- [ ] ¿Se ha respetado que la formalización no añade contenido que el texto no tiene?

Al validar, cambia `estado_revision` a `revisada`/`validada` **en una versión nueva** (no se sobrescribe una validada).

## 4. Escenarios: convención de mundo cerrado

`Formula.evaluar` considera falso lo que el escenario no declara. Consecuencias prácticas:
- Un escenario debe listar **todos** los átomos relevantes, también los que se usan negados (`esta_pavimentada(via1)` si se quiere que NO aplique la regla de vías sin pavimentar).
- Los hechos numéricos se escriben `fn(arg1,…,valor)`: `velocidad(veh1,130)`.
- Un dato numérico ausente hace falsa la comparación (no se supone nada).

Ejemplo de comprobación (art. 48): turismo a 130 en autopista con `esta_pavimentada(via1)` → incumple `ap1-a-g1-autopista`; a 110 → cumple.

## 5. Límites conocidos del motor y mejoras propuestas

1. **Z3 solo ve literales deónticos.** La guarda y los `cmp` se evalúan en Python sobre hechos ground. Propuesta: construir en Z3 `And(guarda_i) ⇒ consecuencia_i` para todas las disposiciones con átomos Bool y variables Real, y pedir `check()` con el universo de hechos como asunciones; así los límites numéricos de arts. 45–54 interactúan (p. ej. existe un vehículo para el que 90 y 80 aplican a la vez; ¿es compatible con 120?).
2. **La clave de acción ignora los argumentos.** Dos acciones `circular_por(c, arcen)` y `circular_por(c, calzada)` chocan igual. Propuesta: clave `accion(argsGrounded)`.
3. **Contrariedad** (`CONTRARIAS`) cubre prohibición/obligación/permiso; las excepciones y especialidades se resuelven solo mediante `relaciones`: por eso hay que declararlas.
4. **Fecha**: `valid_from` ya refleja la última versión en vigor del BOE; `valid_to` queda abierto. El análisis temporal fino (módulo T) necesita una disposición por versión histórica.
5. `z3-solver` no se ha podido instalar en el entorno de generación: **los motores no se han ejecutado sobre el corpus nuevo**; sí se ha comprobado la carga con pydantic, la evaluación ground con `Formula.evaluar` y el linter.
