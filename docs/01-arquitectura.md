# 01 · Arquitectura tecnológica

## 1. Principios de arquitectura

1. **Separación estricta de capas.** El texto, la formalización y la verificación no se mezclan en el mismo módulo ni en el mismo artefacto.
2. **Núcleo determinista.** Dadas las mismas entradas y versiones, el resultado y su orden son idénticos.
3. **Trazabilidad como dato, no como comentario.** Cada fórmula conoce su disposición, su versión y sus hipótesis.
4. **La IA propone; el humano valida.** Ninguna salida de IA entra directamente en la base formal.
5. **Verificación incremental.** El modelo se construye una vez y se consulta muchas veces con `push`/`pop`.
6. **Fallar de forma visible.** Una formalización incompleta o una consulta no concluyente se declara como tal; no se rellena con suposiciones.
7. **Naturaleza de la fuente explícita.** Cada artefacto declara si es norma, codificación administrativa o relación; la ARCI nunca se trata como norma.
8. **Jerarquía desde el inicio.** Rango, desarrollo, habilitación y prevalencia se modelan desde la primera fase; no se usan para ocultar hallazgos.

## 2. Stack

| Componente | Elección propuesta | Motivo |
|---|---|---|
| Lenguaje | Python ≥ 3.12 | Ecosistema, claridad, velocidad de prototipado |
| Motor SMT | `z3-solver` | SAT/SMT, incrementales, unsat cores, optimización |
| Validación de datos | `pydantic` v2 | Esquema ejecutable y errores claros |
| Plantillas | YAML + JSON Schema | Edición humana y validación automática |
| Tests | `pytest`, `hypothesis` | Unitarios, integración y propiedades |
| Calidad | `ruff`, `mypy` | Estilo y tipado |
| Grafo | `networkx` | Relaciones entre disposiciones y exportación |
| CLI | `typer` o `argparse` | Punto de entrada reproducible |
| Interfaz | A decidir en Fase VII | Ver ADR pendiente |
| Persistencia | Ficheros + Git; SQLite opcional | Simplicidad y auditabilidad |

Las versiones exactas se fijan en la Etapa 1 y se registran en el informe de reproducibilidad.

### Componentes diferidos

- **Prolog:** se valorará para razonamiento basado en reglas, excepciones y relaciones normativas complejas. No es requisito inicial.
- **Lean:** se valorará para demostrar propiedades generales del modelo y del sistema de razonamiento. No es requisito inicial.

## 3. Capas y responsabilidades

```mermaid
flowchart LR
    BOE["Textos oficiales<br/>aportados por el usuario"] --> C["Capa de corpus<br/>normas + ARCI + versiones"]
    C --> REG["Registro normativo<br/>rango, competencia, reservas"]
    C --> M["Capa de modelo<br/>disposiciones, infracciones, relaciones"]
    REG --> M
    M --> F["Capa formal<br/>traducción a Z3 + validaciones"]
    F --> E["Capa de motores<br/>A–F · G–I · R · T"]
    E --> O["Orquestación<br/>análisis global"]
    O --> R["Capa de informes<br/>JSON, Markdown, evidencia"]
    R --> U["Interfaz de usuario"]
    IA["Asistencia IA"] -. "propuestas" .-> M
    H["Revisión jurídica"] --> M
```

| Capa | Responsabilidad | No debe hacer |
|---|---|---|
| `corpus` | Recibir, parsear, normalizar, versionar normas y ARCI | Interpretar ni formalizar |
| `registro` | Catalogar rango, competencia, reservas, habilitaciones y relaciones | Declarar nulidad ni sustituir la interpretación |
| `modelo` | Validar disposiciones, infracciones, vocabulario y relaciones | Invocar Z3 |
| `formal` | Traducir disposiciones a fórmulas, declarar axiomas y restricciones temporales | Decidir validez jurídica |
| `motores` | Formular consultas y clasificar resultados (A–F, G–I, R, T) | Redactar conclusiones jurídicas |
| `orquestacion` | Ejecutar pipeline, cachear, ordenar evidencia | Duplicar lógica de motores |
| `informes` | Renderizar, enlazar evidencia, calcular hashes | Introducir hechos nuevos |
| `ui` | Presentar y recoger validación humana | Alterar el modelo sin registro |

## 4. Flujo de datos

```mermaid
sequenceDiagram
    participant U as Usuario
    participant C as Corpus
    participant M as Modelo
    participant Z as Z3
    participant R as Informe
    U->>C: aportar normas y ARCI (fecha de corte / hechos)
    C->>C: verificar, parsear, versionar
    C->>M: disposiciones, infracciones y relaciones
    M->>M: validar esquema, vocabulario y naturaleza
    M->>Z: base formal + axiomas + universo Q + fecha
    Z->>Z: consultas incrementales (A–F, G–I, R, T)
    Z->>R: modelos, cores, perfiles, correspondencias
    R->>U: informe integral + evidencia reproducible
    U->>M: validar/corregir formalización
```

Cada ejecución produce un **bundle de reproducibilidad**: versión del corpus, versión de la ARCI, versión del vocabulario, hash de formalizaciones, versión de Z3, fecha de corte, fecha de hechos, universo `Q`, semilla y orden de consultas.

## 5. Estructura propuesta del repositorio

```
z3-rgc/
├── README.md
├── docs/
│   ├── adr/
│   ├── plantillas/
│   └── esquema/
├── corpus/
│   ├── raw/                 # originales aportados (HTML/XML/PDF/CSV)
│   ├── normalized/          # estructura común por norma y versión
│   ├── arci/                # versiones normalizadas de la codificación
│   └── manifests/           # hashes, fechas, URL, licencia
├── formalizaciones/
│   ├── vocabulario/         # sorts, predicados, acciones, axiomas de puente
│   ├── disposiciones/       # un YAML por disposición o bloque
│   ├── infracciones/        # códigos ARCI vinculados a preceptos
│   └── propuestas/          # salidas de IA pendientes de revisión
├── registro/                # fichas de normas, competencias y relaciones
│   ├── normas/
│   └── relaciones/
├── src/auditoria/
│   ├── corpus/
│   ├── modelo/
│   ├── formal/
│   ├── motores/
│   ├── orquestacion/
│   ├── informes/
│   └── cli/
├── tests/
│   ├── unit/
│   ├── integracion/
│   ├── regresion/
│   └── fixtures/
└── informes/
```

La estructura se considera una **propuesta** hasta la Etapa 1. Cualquier cambio estructural relevante se documenta en un ADR.

## 6. Frontera de la IA

La IA se integra mediante una interfaz explícita, no como dependencia oculta. El diseño es **agnóstico al modelo**: distintos proveedores pueden formalizar el mismo texto, y sus propuestas se registran, comparan y validan por el mismo procedimiento.

```python
class ProposalProvider(Protocol):
    def proponer_formalizacion(self, disposicion: Disposicion) -> PropuestaFormalizacion: ...
    def proponer_predicados(self, texto: str, vocabulario: Vocabulario) -> list[Predicado]: ...
    def detectar_referencias(self, texto: str) -> list[Referencia]: ...
    def proponer_relaciones(self, disposicion: Disposicion, corpus: Corpus) -> list[Relacion]: ...
    def proponer_infraccion(self, codigo_arci: CodigoARCI) -> PropuestaInfraccion: ...
    def proponer_mapeo_arci(self, codigo: CodigoARCI, candidatos: list[Disposicion]) -> MapeoARCI: ...
```

Reglas:

- Las propuestas se guardan con modelo, versión, prompt (hash), fecha y salida cruda.
- Se almacenan en `formalizaciones/propuestas/`, nunca directamente en `disposiciones/`.
- Una propuesta solo pasa a la base formal tras revisión jurídica y queda registrada la transición.
- Si el proveedor no está disponible, el sistema funciona con formalizaciones ya validadas.

## 7. Persistencia y versionado

| Artefacto | Formato | Versionado |
|---|---|---|
| Texto oficial | HTML/XML original + normalizado | Hash y snapshot inmutable |
| Codificación ARCI | CSV/JSON original + normalizado | Versión y fecha de actualización |
| Disposición formalizada | YAML | Git + `valid_from`/`valid_to` |
| Infracción formalizada | YAML | Git + versión ARCI y fecha |
| Relaciones jurídicas | YAML/JSON | Git + versión del corpus |
| Vocabulario | YAML | Git + versión semántica |
| Informe | JSON + Markdown | Git o almacenamiento de salida |
| Evidencia | JSON (modelos, cores, consultas) | Incluida en el bundle |

No se sobrescribe una formalización validada: se crea una nueva versión enlazada.

## 8. Determinismo y reproducibilidad

- Ordenar iteraciones de diccionarios y conjuntos antes de generar fórmulas e informes.
- Prohibir `datetime.now()` dentro del cálculo; la fecha de corte y la fecha de hechos son parámetros.
- Fijar la versión de Z3 y registrar su hash.
- Serializar el modelo Z3 y las consultas para poder repetirlas.
- Los informes incluyen un `run_id` derivado del hash de las entradas, no aleatorio.
- Las validaciones de ARCI y de relaciones se ejecutan en orden determinista y con versión fijada.

## 9. Estrategia de pruebas

| Nivel | Objetivo |
|---|---|
| Unitario | Traducción de fórmulas, validación de esquema, utilidades |
| Propiedades | Idempotencia de normalización, monotonía donde corresponda |
| Integración | Corpus → modelo → Z3 → informe sobre un fixture pequeño |
| Regresión | Casos con defectos sembrados y resultados esperados |
| Mutación | Alterar reglas para comprobar que cada motor detecta el defecto |

Cada motor debe tener, como mínimo, un test positivo, uno negativo y un caso límite.

## 10. Riesgos técnicos

| Riesgo | Impacto | Mitigación |
|---|---|---|
| Cuantificadores y rendimiento en Z3 | Alto | Modo escenarios finitos en el piloto; medición antes de escalar |
| Parsing heterogéneo del BOE | Alto | Normalizador con fixtures y validación contra el original |
| Vocabulario que crece sin control | Medio | Registro y revisión de predicados; versionado |
| Alucinaciones de la IA | Alto | Propuestas separadas + validación humana obligatoria |
| Explosión combinatoria del universo `Q` | Medio | Generación t-wise, caché y presupuesto de consultas |
| Interpretaciones jurídicas divergentes | Alto | Registro de hipótesis y revisión experta |
| Deriva de alcance | Medio | Puertas de decisión en el plan de ejecución |
| Versiones de ARCI desactualizadas | Alto | Manifiesto, fecha y validación de correspondencia |
| Relaciones jurídicas mal declaradas | Alto | Revisión jurídica y tests de coherencia del grafo |
| Complejidad del procedimiento sancionador | Alto | Modelo por fases y prototipo acotado |
| Corpus histórico incompleto | Medio | Declarar cobertura y no suplir con suposiciones |

## 11. Decisiones pendientes

- Framework de interfaz (Fase VII).
- Formato exacto de los snapshots del BOE.
- Necesidad real de SQLite.
- Umbrales de rendimiento y tamaño máximo del universo `Q`.

Se resolverán con ADR cuando llegue su etapa.
