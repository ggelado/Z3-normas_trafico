# 06 · Rigor y trazabilidad

El valor del sistema depende de que sus resultados puedan auditarse. Este documento convierte los principios del plan en mecanismos verificables.

## 1. Reglas de rigor y su verificación

| # | Principio | Mecanismo | Cómo se verifica |
|---|---|---|---|
| RG1 | Toda formalización está vinculada al texto original | `trazabilidad` obligatoria en el esquema | Validación de esquema + test de integridad |
| RG2 | Toda conclusión es reproducible | Bundle con versiones, hashes, `Q` y consultas | Reejecución y comparación de hashes |
| RG3 | Los contraejemplos se reconstruyen | Modelo Z3 serializado + escenario legible | Test que reconstruye el escenario y lo reevalúa |
| RG4 | Las hipótesis son explícitas | Registro `hipotesis` con ID y estado | Validación de que toda fórmula las referencia |
| RG5 | Consistencia lógica ≠ validez jurídica | Clasificación y lenguaje del informe | Revisión de textos + lint de lenguaje prohibido |
| RG6 | Se separan demostración e IA | Estados `propuesta_ia` vs `validada`; incertidumbre | Consulta de estado y trazabilidad del proveedor |
| RG7 | Se conservan versiones históricas | Snapshots inmutables e intervalos de vigencia | Test de que no se sobrescribe un registro validado |
| RG8 | No se declara redundancia sin función jurídica | Campo obligatorio de función + revisión | Bloqueo de cierre sin revisión |
| RG9 | No se concluye por similitud textual | Los motores solo usan `F`; similitud es observación | Revisión de código y tests |
| RG10 | La ARCI no es norma | `naturaleza: codificacion_administrativa`; sin rango | Validación de esquema + informe |
| RG11 | Se distinguen dos fechas | `fecha_corte` y `fecha_hechos` como parámetros | Test de auditoría histórica |
| RG12 | Rango y competencia son distintos | Ficha R con ambos campos | Validación cruzada del registro |
| RG13 | La jerarquía no oculta incompatibilidades | Taxonomía `C1`–`C5`; `C5` conserva evidencia | Test de conflicto con prevalencia |
| RG14 | No se declara absurdidad jurídica | Solo `S1`–`S5`; proporcionalidad fuera del motor | Revisión de lenguaje y clasificación |
| RG15 | Las relaciones jurídicas son explícitas | Grafo tipado y validado | Test de integridad del grafo |

## 2. Cadena de trazabilidad

```mermaid
flowchart LR
    T["Texto BOE / ARCI<br/>snapshot + hash"] --> D["Norma / disposición / código<br/>id + versión"]
    D --> R["Ficha R<br/>rango + competencia"]
    R --> I["Interpretación<br/>hipótesis H-xx"]
    I --> F["Fórmula<br/>AST + SMT-LIB"]
    F --> Q["Consulta<br/>Q-xxxx + fechas"]
    Q --> S["Resultado<br/>sat/unsat/unknown/correspondencia"]
    S --> H["Hallazgo<br/>H-xxxx"]
    H --> E["Evidencia<br/>modelo/core/perfil/ficha"]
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
11. Usar la ARCI como norma o fundamento autónomo.
12. Ocultar una incompatibilidad invocando jerarquía.
13. Declarar que una norma es jurídicamente absurda por un resultado extraño.
14. Ignorar la fecha de comisión de los hechos en materia sancionadora.
15. Atribuir rango normativo a instrucciones, circulares, guías o catálogos sin fundamento.
16. Aplicar jerarquía o competencia sin identificar el presupuesto jurídico.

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
| Correspondencia ARCI | Códigos con precepto, calificación y versión / total | Calidad de la codificación |
| Cobertura del registro | Normas con ficha completa / total | Calidad de la capa jurídica |
| Trazabilidad temporal | Hallazgos con versión y fecha / total | Auditoría histórica |
| Conflictos con prevalencia documentada | `C5` con mecanismo y fundamento / total | Calidad del análisis jerárquico |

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
8. **Versión de la ARCI:** una codificación desactualizada produce discrepancias que deben atribuirse a la versión.
9. **Registro incompleto:** una ficha sin competencia o fundamento limita las alertas `J1`–`J6`.
10. **Pluralidad de fuentes:** la relación entre norma estatal, autonómica y europea exige análisis competencial, no una regla automática.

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
