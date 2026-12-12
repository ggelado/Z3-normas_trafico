# 12 · Registro de jerarquía, rango y competencia normativa

> **Módulo R.** Infraestructura permanente del proyecto. No es un motor de deducción: es una base de conocimiento jurídica y un conjunto de validaciones estructurales que alimenta a los motores A (consistencia), F (jerarquía) y T (temporalidad).
>
> **Fundamentos:** [13 · Jerarquía normativa española](./13-jerarquia-normativa-espanola.md).

## 1. Objetivo

Identificar y documentar el **rango, la naturaleza, el origen, la competencia y los límites** de cada disposición incorporada.

El sistema no clasifica documentos por su título. Estudia la naturaleza jurídica real de cada disposición y la fundamenta en preceptos oficiales.

## 2. Categorías normativas

### A. Constitución Española

Norma suprema del ordenamiento. Se identifican:

- principios;
- derechos;
- reservas de ley;
- distribución territorial de competencias;
- reglas de producción normativa.

### B. Normas con rango de ley

Se distinguen:

1. Leyes orgánicas.
2. Leyes ordinarias.
3. Reales decretos legislativos.
4. Textos articulados.
5. Textos refundidos.
6. Reales decretos-leyes.
7. Leyes autonómicas, en su ámbito competencial.

Se documentan diferencias, procedimiento de aprobación, límites materiales y relación con otras normas.

**Regla:** no existe una superioridad general de la ley orgánica sobre la ley ordinaria. Ambas tienen rango de ley; la Constitución reserva determinadas materias a la ley orgánica y exige un procedimiento específico. La clasificación debe basarse en la reserva y el procedimiento, no en una jerarquía inventada.

### C. Normas reglamentarias estatales

Se documentan:

1. Reales decretos aprobados por el Consejo de Ministros.
2. Órdenes ministeriales.
3. Órdenes ministeriales conjuntas.
4. Resoluciones administrativas con contenido normativo, cuando jurídicamente proceda.
5. Otras disposiciones reglamentarias de órganos administrativos, según habilitación y competencia.

Se identifica qué órgano puede aprobar cada tipo y sus límites.

### D. Normativa autonómica

Se incorporan:

1. Estatutos de Autonomía.
2. Leyes autonómicas.
3. Decretos legislativos autonómicos.
4. Decretos-leyes autonómicos, cuando estén previstos.
5. Decretos de los gobiernos autonómicos.
6. Órdenes de las consejerías.

Se estudia la distribución de competencias Estado–Comunidades Autónomas.

**Regla:** una norma estatal no prevalece automáticamente sobre una autonómica por el hecho de ser estatal. Primero se comprueba qué Administración tiene atribuida la competencia sobre la materia.

### E. Normativa local

Se estudian:

1. Ordenanzas municipales.
2. Reglamentos orgánicos municipales.
3. Reglamentos y otras disposiciones locales.
4. Bandos y actos de autoridad, distinguiendo cuándo son normativos y cuándo simples actos administrativos.

Se identifican límites y la legislación estatal o autonómica que les sirve de fundamento.

### F. Derecho de la Unión Europea

Categoría separada para:

1. Derecho originario: tratados constitutivos y modificaciones.
2. Reglamentos europeos.
3. Directivas europeas.
4. Decisiones.
5. Otros actos jurídicos de la Unión.

Se distingue naturaleza, aplicabilidad, efecto directo cuando proceda y relación con el Derecho nacional.

**Regla:** no se tratan todos los instrumentos europeos como equivalentes. Un reglamento europeo y una directiva tienen naturaleza y efectos distintos.

### G. Tratados internacionales

Se identifica su incorporación al ordenamiento español, publicación, ámbito de aplicación y relación con las normas internas, conforme a la Constitución y al Derecho internacional.

### H. Fuentes complementarias y documentos no normativos

Se diferencian expresamente:

- costumbre;
- principios generales del Derecho;
- jurisprudencia;
- instrucciones y circulares administrativas;
- criterios interpretativos;
- manuales y guías administrativas;
- bases de datos y catálogos de infracciones, como la ARCI.

**Regla:** no se atribuye automáticamente rango normativo a documentos que no lo tienen. La ARCI es codificación administrativa, no norma.

## 3. Ficha obligatoria de cada norma

| Campo | Descripción |
|---|---|
| `id` | Identificador único y estable |
| `denominacion` | Denominación oficial |
| `numero` | Número, si existe |
| `fecha` | Fecha de la disposición |
| `organo_emisor` | Órgano que la aprueba |
| `tipo_disposicion` | Ley orgánica, real decreto, orden, directiva, etc. |
| `naturaleza_juridica` | Naturaleza real, no solo el título |
| `rango` | Constitucional, ley, reglamento, autonómico, local, UE, internacional |
| `fundamento` | Precepto constitucional o legal que fundamenta su aprobación |
| `ambito_territorial` | Estado, Comunidad Autónoma, entidad local, UE |
| `ambito_material` | Materia regulada |
| `competencia_organo` | Competencia del órgano emisor |
| `publicacion` | Fecha y boletín oficial |
| `entrada_vigor` | Fecha de entrada en vigor |
| `modificacion` | Última modificación |
| `derogacion` | Fecha de derogación, si existe |
| `vigencia` | Estado de vigencia |
| `desarrolla` | Normas que desarrolla |
| `modifica` | Normas que modifica |
| `deroga` | Normas que deroga |
| `relacionadas` | Otras relaciones relevantes |
| `fuente_oficial` | URL y fecha de consulta |
| `articulos_justificacion` | Preceptos exactos que justifican la clasificación |

**Distinción clave:** el rango de la norma no es lo mismo que la competencia del órgano que la aprueba. Una norma puede tener rango reglamentario y ser dictada por un órgano competente, o tener rango reglamentario y exceder su competencia. El registro guarda ambos datos por separado.

## 4. Relaciones normativas

El registro documenta, como mínimo:

1. Jerarquía normativa.
2. Reserva de ley.
3. Reserva de ley orgánica.
4. Delegación legislativa.
5. Potestad reglamentaria.
6. Competencia estatal, autonómica y local.
7. Especialidad.
8. Temporalidad.
9. Derogación expresa y tácita.
10. Límites de los reglamentos.
11. Relaciones entre Derecho de la UE y Derecho interno.
12. Incorporación y aplicación de tratados internacionales.

**Regla:** no se aplican automáticamente. Antes se identifican los hechos y presupuestos jurídicos que permiten utilizarlos.

## 5. Fuentes oficiales

La clasificación se basa prioritariamente en textos oficiales:

- Constitución Española: artículos 9.3, 81 a 86, 93 a 96, 97, 103, 106 y 137 a 150.
- Código Civil: artículo 1 y disposiciones relevantes del título preliminar.
- Ley 50/1997, de 27 de noviembre, del Gobierno.
- Ley 39/2015, de 1 de octubre, del Procedimiento Administrativo Común.
- Ley 40/2015, de 1 de octubre, de Régimen Jurídico del Sector Público.
- Estatutos de Autonomía y normas de distribución de competencias aplicables.
- Tratados de la Unión Europea y Tratado de Funcionamiento de la Unión Europea.
- Normativa europea aplicable a la materia.

Fuentes primarias: BOE, diarios oficiales autonómicos, DOUE y boletines oficiales correspondientes.

Cada conclusión se enlaza con el precepto exacto que la fundamenta.

## 6. Uso en la auditoría

El registro es una **capa de información jurídica** disponible desde el inicio.

### 6.1. Detección

La primera fase detecta contradicciones sin descartarlas automáticamente por jerarquía. El registro no se usa para borrar hallazgos.

### 6.2. Consulta

El sistema consulta el registro para determinar:

- si existe relación jerárquica;
- si existe reserva de ley;
- si el órgano emisor tenía competencia;
- si la disposición reglamentaria desarrolla correctamente una ley;
- si existe posible extralimitación reglamentaria;
- si el conflicto se explica por competencias diferentes;
- si procede estudiar especialidad o temporalidad;
- si existe posible incompatibilidad con el Derecho de la UE.

### 6.3. Distinciones obligatorias

| Código | Categoría | Naturaleza |
|---|---|---|
| `J1` | Contradicción lógica detectada | Resultado formal |
| `J2` | Conflicto normativo aparente | Alerta |
| `J3` | Posible infracción de jerarquía | Alerta jurídica |
| `J4` | Posible invasión de competencias | Alerta jurídica |
| `J5` | Posible exceso de potestad reglamentaria | Alerta jurídica |
| `J6` | Conflicto que exige interpretación jurídica | No concluyente |

No se declara automáticamente la nulidad. Se genera un hallazgo fundamentado y trazable para revisión jurídica.

## 7. Resultados esperados

1. Catálogo de tipos de normas.
2. Ficha jurídica individual de cada norma.
3. Mapa de relaciones jerárquicas.
4. Mapa de distribución de competencias.
5. Registro de reservas de ley.
6. Registro de habilitaciones reglamentarias.
7. Mapa de dependencias entre normas.
8. Sistema de alertas sobre posibles infracciones de jerarquía o competencia.

## 8. Modelo de datos

### 8.1. Entidad `Norma`

Campos de la ficha de §3, más:

```yaml
id: "ES-RDL-6-2015"
tipo_disposicion: "real_decreto_legislativo"
rango: "ley"
naturaleza_juridica: "texto_refundido"
competencia:
  ambito: "estado"
  organo: "cortes_generales"
  fundamento: "CE art. 149.1.18"
reservas: []
habilitaciones: []
```

### 8.2. Entidades auxiliares

| Entidad | Campos |
|---|---|
| `Competencia` | `ambito`, `organo`, `materia`, `fundamento`, `estado` |
| `Reserva` | `tipo` (`ley`/`ley_organica`), `materia`, `precepto`, `estado` |
| `Habilitacion` | `norma_habilitante`, `norma_habilitada`, `materia`, `limites`, `estado` |
| `RelacionJerarquica` | `origen`, `destino`, `tipo`, `fundamento`, `estado` |

### 8.3. Tipos de disposición

`constitucion`, `ley_organica`, `ley_ordinaria`, `real_decreto_legislativo`, `texto_articulado`, `texto_refundido`, `real_decreto_ley`, `ley_autonomica`, `estatuto_autonomia`, `decreto_legislativo_autonomico`, `decreto_ley_autonomico`, `real_decreto`, `orden_ministerial`, `orden_conjunta`, `resolucion_normativa`, `decreto_autonomico`, `orden_consejeria`, `ordenanza_local`, `reglamento_organico_local`, `bando`, `reglamento_ue`, `directiva_ue`, `decision_ue`, `tratado`, `otro`.

### 8.4. Rangos

`constitucional`, `ley`, `reglamento`, `ley_autonomica`, `reglamento_autonomico`, `local`, `ue_originario`, `ue_derivado`, `internacional`, `no_normativo`.

El rango `no_normativo` se usa solo para documentos auxiliares como la ARCI, que no son disposiciones.

### 8.5. Esquemas y plantillas

- [norma.schema.json](./esquema/norma.schema.json) y [plantilla-norma.yaml](./plantillas/plantilla-norma.yaml).
- [disposicion.schema.json](./esquema/disposicion.schema.json) y [plantilla-disposicion.yaml](./plantillas/plantilla-disposicion.yaml).
- [infraccion.schema.json](./esquema/infraccion.schema.json) y [plantilla-infraccion.yaml](./plantillas/plantilla-infraccion.yaml).

Los ejemplos sintéticos validan contra esos esquemas y se usan como fixtures.

## 9. Reglas de oro

1. La naturaleza jurídica se fundamenta, no se presume por el título.
2. Rango y competencia son dimensiones distintas.
3. La ley orgánica no es superior a la ley ordinaria en general.
4. La norma estatal no prevalece automáticamente sobre la autonómica.
5. La ARCI no tiene rango.
6. Toda conclusión enlaza el precepto exacto.
7. La jerarquía no declara nulidad.
8. El registro se versiona y se reutiliza en todas las auditorías.

## 10. Criterios de aceptación

- Existe una ficha completa por cada norma del corpus.
- Cada ficha tiene fundamento, competencia y fuente.
- El catálogo de tipos cubre las categorías A–H.
- Las relaciones jerárquicas y competenciales están tipadas.
- Las reservas y habilitaciones están registradas.
- Las alertas `J1`–`J6` se distinguen.
- Ninguna ficha usa el título como única base de clasificación.
- La ARCI queda fuera del catálogo normativo.
