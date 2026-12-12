# Reglas de formalización lógica formal para Z3

Este documento establece las reglas obligatorias para formalizar disposiciones jurídicas del RD 1428/2003 (y del resto del corpus) como fórmulas Z3 en el sistema de auditoría.

## 1. Prohibición absoluta: no usar scripts con palabras clave

**Está terminantemente prohibido** usar scripts, expresiones regulares o detección por "palabras clave" para asignar modalidades, predicados o fórmulas de forma automática o semiautomática.

Ejemplos de lo que NO se debe hacer:
- Detectar "prohíbe" → asignar `modalidad: prohibicion` sin leer el texto.
- Detectar "velocidad" → asignar `pred: velocidad_maxima` sin analizar el contexto jurídico.
- Mapeos de diccionario palabra→predicado que sustituyan el análisis jurídico.

## 2. Obligatorio: análisis jurídico artículo por artículo

Cada disposición debe formalizarse **leyendo su texto completo** (campo `texto_original` del YAML) y analizando su significado jurídico real:

1. **Identificar la modalidad deóntica** (obligación, prohibición, permiso, facultad, exención, competencia) basada en el sentido jurídico del precepto, no en la presencia de una palabra.
2. **Definir predicados específicos del dominio de tráfico** que capturen los elementos fácticos y jurídicos relevantes (vehículo, conductor, vía, velocidad, tasa de alcohol, casco, cinturón, prioridad, etc.).
3. **Construir fórmulas lógicas compuestas** (`and`, `or`, `not`) que representen las condiciones, excepciones y consecuencias del precepto.
4. **Justificar cada formalización** con una explicación basada en el texto del BOE, registrada en el campo `justificacion`.

## 3. Estructura de fórmulas Z3

Las fórmulas deben seguir el AST definido en `src/auditoria/modelo/formula.py`:

- Predicado atómico: `{"pred": "nombre", "args": ["arg1", "arg2", ...]}`
- Conjunción: `{"and": [f1, f2, ...]}`
- Disyunción: `{"or": [f1, f2, ...]}`
- Negación: `{"not": f1}`

Cada fórmula debe tener **exactamente un operador** (pred, and, or o not).

## 4. Trazabilidad y estado

- Toda formalización queda en `estado_revision: "propuesta_ia"` (pendiente de validación humana).
- El campo `hipotesis` debe registrar `estado: "propuesta"` con descripción de la interpretación realizada.
- El campo `trazabilidad.hash_texto` debe contener el SHA-256 del texto original del BOE.
- **Ninguna formalización entra directamente en la base formal sin validación humana.**

## 5. Prohibición de lenguaje de invalidez

Ninguna formalización ni resultado del motor puede declarar invalidez, nulidad o derogación de una disposición. Los resultados son alertas de revisión con evidencias, nunca calificación jurídica definitiva.

## 6. Vocabulario

Los predicados y acciones deben ser coherentes entre disposiciones. Si se introduce un nuevo predicado, debe ampliarse el vocabulario declarado y documentarse su significado.

## Referencias

- [03 · Modelo formal](./03-modelo-formal.md) — esquema de disposición y fórmulas Z3
- [04 · Motores de verificación](./04-motores-de-verificacion.md) — cómo se usan las fórmulas en Z3
- [10 · Objetivo principal](./10-objetivo-principal-y-prioridades.md) — invariantes del proyecto
