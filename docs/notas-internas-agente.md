# Notas internas del agente — Reglas de trabajo para formalización RGC

## 1. Antes de escribir cualquier artículo
- Leer **todo** el texto fuente en `corpus/rgc/fuente/unidades.json` (campo `parrafos`, **todos los párrafos**, no solo los primeros).
- Leer el vocabulario cerrado en `vocabulario/rgc.yaml`: buscar los predcadios y acciones exactos. Si no existe, **no inventar**; añadir al vocabulario o usar uno existente.
- Leer un artículo ya validado que pase el linter (ej. `art-32.yaml`, `art-2.yaml`) como plantilla de estructura.

## 2. Después de crear cada archivo
- Ejecutar inmediatamente:
  ```bash
  python -m auditoria.autoria.lint --raiz .
  ```
- No pasar al siguiente artículo hasta que el archivo no produzca errores propios. Corregir antes de seguir.

## 3. Estructura obligatoria para cada disposición
- `consecuencia` debe ser un mapa inline: `{accion: nombre, args: [...]}` o `{estado: nombre_pred, args: [...]}`.
- `variables` debe declarar todas las variables con su sort (ej. `{c: Conductor, v: Vehiculo}`). **Nunca** poner un sort directamente como valor de argumento.
- Si el texto tiene "salvo/excepto", usar el campo `excepciones`.
- Si hay magnitudes numéricas, usar `cmp` en el `supuesto`, no en texto plano.
- Todas las variables usadas en `supuesto` y `consecuencia` deben estar declaradas en `variables`.

## 4. Flujo de trabajo
- Trabajar en lotes pequeños (1-2 artículos).
- Ejecutar linter, corregir, comitear, pushear.
- No acumular artículos sin validar.

## 5. Cuando haya duda
- Si no se sabe cómo modelar una frase del texto legal, **parar y preguntar** antes de escribir algo aproximado.

## 6. Vocabulario
- No tocar definiciones de `vocabulario/rgc.yaml` sin aviso previo y acuerdo.
- Si falta un predicado o acción, abrir la cuestión y esperar decisión.
