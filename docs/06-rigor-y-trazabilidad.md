# 06 · Rigor y trazabilidad

El valor del sistema depende de que sus resultados puedan auditarse. Este documento convierte los principios del plan en mecanismos verificables.

## 1. Reglas de rigor y su verificación

| # | Principio | Mecanismo | Cómo se verifica |
|---|---|---|---|
| R1 | Toda formalización está vinculada al texto original | `trazabilidad` obligatoria en el esquema | Validación de esquema + test de integridad |
| R2 | Toda conclusión es reproducible | Bundle con versiones, hashes, `Q` y consultas | Reejecución y comparación de hashes |
| R3 | Los contraejemplos se reconstruyen | Modelo Z3 serializado + escenario legible | Test que reconstruye el escenario y lo reevalúa |
| R4 | Las hipótesis son explícitas | Registro `hipotesis` con ID y estado | Validación de que toda fórmula las referencia |
| R5 | Consistencia lógica ≠ validez jurídica | Clasificación y lenguaje del informe | Revisión de textos + lint de lenguaje prohibido |
| R6 | Se separan demostración e IA | Estados `propuesta_ia` vs `validada`; incertidumbre | Consulta de estado y trazabilidad del proveedor |
| R7 | Se conservan versiones históricas | Snapshots inmutables e intervalos de vigencia | Test de que no se sobrescribe un registro validado |
| R8 | No se declara redundancia sin función jurídica | Campo obligatorio de función + revisión | Bloqueo de cierre sin revisión |
| R9 | No se concluye por similitud textual | Los motores solo usan `F`; similitud es observación | Revisión de código y tests |

## 2. Cadena de trazabilidad

```mermaid
flowchart LR
    T["Texto BOE<br/>snapshot + hash"] --> D["Disposición<br/>id + versión"]
    D --> I["Interpretación<br/>hipótesis H-xx"]
    I --> F["Fórmula<br/>AST + SMT-LIB"]
    F --> Q["Consulta<br/>Q-xxxx"]
    Q --> R["Resultado<br/>sat/unsat/unknown"]
    R --> H["Hallazgo<br/>H-xxxx"]
    H --> E["Evidencia<br/>modelo/core/perfil"]
```

Cada flecha debe ser navegable en el informe. Un hallazgo sin cadena completa no se publica.

## 3. Ciclo de vida de una formalización

```mermaid
stateDiagram-v2
    [*] --> borrador
    borrador --> propuesta_ia: propuesta automática
    propuesta_ia --> revisada: revisión jurídica
    revisada --> validada: aprobación
    validada --> obsoleta: reforma o corrección
    propuesta_ia --> borrador: rechazo motivado
```

Requisitos por transición:

| Transición | Requisito |
|---|---|
| `borrador → propuesta_ia` | Texto y fuente verificados |
| `propuesta_ia → revisada` | Revisor identificado; hipótesis registradas |
| `revisada → validada` | Aprobación explícita; tests de esquema y traducción |
| `validada → obsoleta` | Nueva versión enlazada; motivo documentado |

Solo `validada` se usa en análisis oficiales.

## 4. Prácticas prohibidas

1. Declarar invalidez, nulidad o derogación automática.
2. Concluir redundancia por parecido textual.
3. Ocultar una hipótesis interpretativa para que el modelo cuadre.
4. Introducir texto jurídico no verificado contra el BOE.
5. Modificar una formalización validada sin nueva versión.
6. Presentar una salida de IA como resultado demostrado.
7. Añadir predicados ad hoc sin registrarlos en el vocabulario.
8. Publicar un informe sin universo `Q` ni limitaciones.
9. Usar `unknown` de Z3 como si fuera `sat` o `unsat`.
10. Comparar disposiciones por parejas como estrategia principal.

## 5. Registro de hipótesis

Formato:

```yaml
id: H-03
descripcion: "«Arcén» se interpreta como parte de la vía a efectos de circulación"
disposiciones: [EJEMPLO-LEY:art-4.2]
alternativas:
  - "Arcén excluido de la calzada pero no de la vía"
estado: validada
revisor: "..."
fecha: 2026-01-15
impacto: "Afecta a los motores A y F"
```

Reglas:

- Una hipótesis no puede contradecir el texto sin justificación explícita.
- Las alternativas se conservan, no se borran.
- Cambiar una hipótesis invalida los resultados que dependían de ella; se recalcula.
- Los informes listan las hipótesis activas.

## 6. Registro de auditoría

Cada acción relevante deja traza:

| Campo | Contenido |
|---|---|
| `timestamp` | Fecha y hora |
| `actor` | Persona o proceso |
| `accion` | Crear, revisar, validar, analizar, corregir |
| `objeto` | ID de disposición, hipótesis o informe |
| `antes` / `despues` | Hash o diff |
| `motivo` | Justificación, obligatoria en cambios |

El registro es append-only.

## 7. Métricas de calidad

| Métrica | Definición | Uso |
|---|---|---|
| Cobertura de formalización | Disposiciones validadas / disposiciones del ámbito | Saber qué falta |
| Precisión | Hallazgos confirmados / hallazgos reportados | Medir falsos positivos |
| Exhaustividad | Defectos sembrados detectados / sembrados | Medir falsos negativos |
| Trazabilidad | Hallazgos con cadena completa / total | Puerta de publicación |
| Acuerdo entre revisores | Concordancia en formalizaciones | Calidad interpretativa |
| Cobertura de `Q` | Escenarios cubiertos / universo definido | Solidez del análisis |
| Reproducibilidad | Ejecuciones idénticas / total | Confianza en el pipeline |

Los umbrales se fijan en la Etapa 7 con datos reales.

## 8. Limitaciones declaradas

El sistema debe declarar siempre:

1. **Incompletitud del modelo:** no todo el texto está formalizado.
2. **Relatividad a `Q`:** redundancia y cobertura dependen del universo.
3. **Pluralidad interpretativa:** una formalización es una lectura validada, no la única posible.
4. **Límites de decisión:** Z3 puede devolver `unknown`, especialmente con cuantificadores.
5. **Dependencia de axiomas:** los axiomas de puente y de dominio condicionan los resultados.
6. **Ausencia de calificación jurídica:** el sistema no sustituye al jurista.
7. **Errores de extracción:** el corpus puede contener errores de parsing; se mitiga con verificación literal.

## 9. Advertencia de uso

Los informes incluyen, de forma visible:

> Este informe presenta resultados de verificación lógica bajo un modelo formal y unas hipótesis interpretativas explícitas. No constituye asesoramiento jurídico ni declaración de validez, nulidad o derogación. Toda calificación jurídica requiere revisión humana.

## 10. Qué hace «auditable» a un resultado

Un resultado es auditable si otra persona puede:

1. localizar el texto exacto y su versión;
2. leer la interpretación y sus alternativas;
3. reconstruir la fórmula;
4. reevaluar la consulta con la misma versión de Z3;
5. obtener el mismo resultado;
6. entender por qué se clasificó así;
7. identificar qué no se ha modelado.

Si falla cualquiera de los siete puntos, el resultado no es auditable.
