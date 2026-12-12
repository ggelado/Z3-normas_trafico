# Plantilla de informe de auditoría lógica

> **Advertencia:** este informe presenta resultados de verificación lógica bajo un modelo formal y unas hipótesis interpretativas explícitas. No constituye asesoramiento jurídico ni declaración de validez, nulidad o derogación.

## 1. Resumen ejecutivo

- **Corpus:** [normas y versiones]
- **Fecha de corte:** [YYYY-MM-DD]
- **Disposiciones analizadas:** [n]
- **Hallazgos:** [n] demostrados · [n] posibles · [n] relaciones · [n] no concluyentes
- **Limitación principal:** [una frase]

## 2. Metodología

- Modelo formal: [versión]
- Vocabulario: [versión]
- Universo `Q`: [n consultas, criterio de generación]
- Axiomas de puente activos: [lista]
- Herramientas: [Python, Z3, versiones]

## 3. Corpus y versiones

| Norma | Rango | Snapshot | Vigencia | Hash |
|---|---|---|---|---|
| | | | | |

## 4. Hipótesis interpretativas

| ID | Descripción | Disposiciones | Estado |
|---|---|---|---|
| H-01 | | | |

## 5. Hallazgos

### H-0001 · [título breve]

- **Artículo afectado:** [id]
- **Norma:** [norma, rango]
- **Tipo:** [motor · subcódigo]
- **Relacionados:** [ids]
- **Hipótesis:** [IDs]
- **Fórmula:** [texto y SMT-LIB]
- **Resultado:** [sat / unsat / unknown / perfil]
- **Contraejemplo:** [escenario o «no procede»]
- **Explicación:** [lenguaje claro]
- **Incertidumbre:** [demostrado / condicionado / probabilistico / no concluyente]
- **Recomendación:** [revisión sugerida]
- **Evidencia:** [consulta, modelo, hashes]

## 6. Contraejemplos

[Escenarios reconstruibles, uno por bloque]

## 7. Relaciones lógicas

### Implicaciones

| Origen | Consecuencia | Fuerza | Soporte |
|---|---|---|---|
| | | | |

### Redundancias

| Disposición | Clase | Aporte | Función jurídica | Revisión |
|---|---|---|---|---|
| | | | | |

## 8. Cobertura

| Bloque | Escenarios | Cubiertos | Cobertura | Lagunas |
|---|---|---|---|---|
| | | | | |

## 9. Limitaciones

- [Qué no se ha modelado]
- [Relatividad a `Q`]
- [Resultados `unknown`]
- [Hipótesis no validadas]

## 10. Anexo técnico

- `run_id`:
- Hash del corpus:
- Hash del vocabulario:
- Versión de Z3:
- Consultas: `evidencia/consultas.json`
- Modelos: `evidencia/modelos.json`
- Cores: `evidencia/cores.json`
- Perfiles: `evidencia/perfiles.json`
