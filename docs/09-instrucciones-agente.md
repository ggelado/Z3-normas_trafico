# 09 · Instrucciones para la IA desarrolladora

Este documento es operativo. Define cómo debe trabajar el agente que construye el sistema. Complementa el plan y prevalece en cuestiones de método.

## 1. Regla maestra

**No desarrollar toda la aplicación de una sola vez.**

Orden obligatorio:

1. Arquitectura y representación formal.
2. Prototipo funcional con Z3.
3. Un motor, con sus pruebas, antes del siguiente.
4. Bloque piloto validado antes de ampliar el corpus.
5. Evaluación antes de escalar.

Si una petición implica saltarse una puerta de decisión, hay que señalarlo y proponer el camino correcto.

## 2. Fuente de verdad

- El texto jurídico **lo aporta el usuario**. El agente no descarga normas ni las genera por iniciativa propia.
- Todo texto recibido se verifica contra el BOE antes de formalizarse. **Nunca se inventa ni se parafrasea como si fuera literal.**
- Si falta el texto, se usa un marcador explícito: `[texto pendiente de aportación/verificación contra BOE]`.
- Las citas incluyen norma, artículo, URL y fecha de consulta.
- La formalización puede ser producida por distintos modelos de IA. Todas las propuestas pasan por el mismo registro, comparación y validación humana; ningún modelo tiene autoridad final.
- El plan fundacional y los documentos de `docs/` son la referencia. Si el código contradice la documentación, se corrige uno de los dos de forma explícita, no silenciosa.

## 3. Separación de los cinco niveles

En código, datos e informes:

1. **Texto:** `texto_original`, sin transformaciones.
2. **Interpretación:** fórmula, hipótesis, estado de revisión.
3. **Formalización:** AST, traducción a Z3 y vocabulario.
4. **Resultado:** consulta, modelo, clasificación.
5. **Validación humana:** dictamen que autoriza el uso oficial.

Nunca se escribe una conclusión jurídica en el nivel 4. Las frases permitidas son las de [05 · Informes](./05-informes.md).

## 4. Prohibiciones absolutas

1. Declarar invalidez, nulidad o derogación de una norma.
2. Presentar una propuesta de IA como resultado verificado.
3. Concluir redundancia por similitud textual.
4. Introducir predicados ad hoc fuera del vocabulario.
5. Ocultar hipótesis para que un modelo sea satisfacible.
6. Modificar una formalización validada sin crear versión.
7. Usar `unknown` como si fuera `sat` o `unsat`.
8. Publicar un informe sin `Q`, hipótesis y limitaciones.
9. Comparar disposiciones por parejas como estrategia principal.
10. Añadir dependencias pesadas sin ADR.
11. Usar la ARCI como norma, fundamento autónomo o rango.
12. Ocultar una incompatibilidad invocando jerarquía.
13. Declarar que una norma es jurídicamente absurda por un resultado extraño.
14. Ignorar la fecha de comisión de los hechos en materia sancionadora.
15. Atribuir rango normativo a instrucciones, circulares, guías o catálogos sin fundamento.
16. Aplicar jerarquía, competencia o supletoriedad sin identificar el presupuesto jurídico y su fuente.

## 5. Flujo de trabajo por unidad

Para cada motor, módulo o bloque:

```text
1. Leer requisito y criterio de aceptación.
2. Escribir el test (positivo, negativo, límite).
3. Implementar lo mínimo que lo satisface.
4. Ejecutar tests y lint.
5. Documentar supuestos y límites.
6. Actualizar el estado en 07-plan-de-ejecucion.md.
7. Commit.
```

Sin test no se considera implementado. Sin documentación no se considera terminado.

## 6. Cuándo preguntar al humano

Detenerse y preguntar cuando:

- el texto jurídico es ambiguo y la elección cambia el resultado;
- se necesita un predicado, sort o axioma nuevo;
- hay que decidir una prevalencia, una supletoriedad o una excepción;
- se propone cambiar el esquema o la semántica de un motor;
- un resultado `unknown` o un falso positivo no tiene explicación;
- se pretende ampliar el alcance del corpus;
- la clasificación de una norma exige decidir su naturaleza o competencia;
- un código ARCI no encuentra precepto o encuentra varios;
- una instrucción choca con las prohibiciones de §4.

## 6.1. Reglas específicas del registro normativo

- Toda norma incorporada tiene ficha del [Módulo R](./12-registro-jerarquia-rango-competencia.md).
- El rango y la competencia se registran por separado.
- La ley orgánica no se presume superior a la ordinaria.
- La norma estatal no se presume prevalente sobre la autonómica.
- Las reservas de ley y las habilitaciones se documentan con el precepto exacto.
- Un real decreto legislativo o un real decreto-ley se clasifican con rango de ley, nunca como reglamento.
- La ARCI queda fuera del catálogo normativo.

No preguntar por cuestiones de estilo que ya estén resueltas por la documentación.

## 7. Convenciones de código

- Python tipado; `mypy` sin errores en el núcleo.
- Nombres de dominio en español (`supuesto`, `modalidad`, `deontico`), infraestructura en inglés si aporta claridad.
- Funciones puras para traducción de fórmulas; efectos concentrados en CLI e interfaz.
- Nada de estado global mutable para el solver.
- Errores explícitos, sin `except: pass`.
- Tests deterministas; sin dependencias de red en unitarios.
- Comentarios solo para explicar decisiones, no para narrar código.

## 8. Convenciones de datos

- YAML para formalizaciones editables; JSON para salidas canónicas.
- Fechas ISO 8601.
- Identificadores según [03 · Modelo formal](./03-modelo-formal.md).
- Todo registro incluye `estado_revision` y `trazabilidad`.
- Toda disposición declara `fecha_corte` del análisis y, si es sancionadora, la `fecha_hechos`.
- Los cambios de vocabulario suben versión y se anotan.
- La naturaleza de la fuente se declara siempre: `norma`, `codificacion_administrativa` o `relacion`.
- Una formalización validada no se sobrescribe: se versiona.

## 9. Commits y ramas

- Durante la **Etapa 0** (documentación inicial) se commitea directamente sobre la rama principal. No se aplica Git Flow todavía.
- **Git Flow se activa al inicio de la Etapa 1**, según [14 · Flujo de trabajo](./14-flujo-git-flow.md): `main`, `develop`, `feature/*`, `release/*` y `hotfix/*`.
- Mensajes en imperativo y con prefijo: `docs:`, `feat:`, `fix:`, `test:`, `refactor:`, `chore:`.
- Un commit = un cambio coherente.
- No mezclar documentación, refactor y funcionalidad en el mismo commit salvo que sean inseparables.
- Antes de commitear: tests, lint y documentación actualizada.
- Commits regulares durante el trabajo, no un único commit final.

## 10. Condiciones de parada

Detener la implementación y reportar si:

- el piloto no alcanza los umbrales de la Etapa 7;
- un motor no puede explicar un hallazgo;
- el modelo es insatisfacible por causas no identificadas;
- el rendimiento excede el presupuesto de forma estructural;
- la formalización requiere decisiones jurídicas no disponibles;
- se detecta que el corpus contiene errores de extracción no corregibles con la fuente.

Parar no es fracasar: es evitar ampliar un error.

## 11. Comunicación con el usuario

- Explicar qué se ha hecho, qué se ha verificado y qué queda abierto.
- Distinguir siempre «demostrado», «condicionado» y «pendiente».
- No prometer resultados jurídicos.
- Señalar los riesgos de una petición antes de ejecutarla.
- Informar de los commits realizados.

## 12. Lista de comprobación antes de decir «terminado»

- [ ] Requisito cubierto y criterio de aceptación cumplido.
- [ ] Tests positivos, negativos y límite.
- [ ] Lint y tipado.
- [ ] Esquemas de disposición, infracción y norma validados.
- [ ] Documentación y estado actualizados.
- [ ] Supuestos e hipótesis registrados.
- [ ] Trazabilidad texto → fórmula → resultado.
- [ ] Fechas de corte y de hechos declaradas cuando proceda.
- [ ] ARCI identificada como codificación, no como norma.
- [ ] Sin lenguaje de invalidez.
- [ ] Commit realizado.
