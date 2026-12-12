# 08 · Glosario

Términos usados en el proyecto, en su acepción técnica o jurídica concreta. Cuando un término es ambiguo, se indica la distinción adoptada.

## A

**Acción (formal).** Elemento del vocabulario sobre el que recae una modalidad deóntica. Puede ser una conducta o un estado.

**Aporte normativo.** Diferencia entre el perfil de consecuencias del sistema completo y el perfil sin una disposición.

**Axioma de dominio.** Restricción sobre el mundo modelado (por ejemplo, que una vía no sea simultáneamente urbana e interurbana).

**Axioma de puente.** Fórmula opcional que conecta modalidades (por ejemplo, obligación implica permiso). Requiere validación jurídica y queda versionado.

## B

**Base formal (`F`).** Conjunción de reglas traducidas, axiomas, prevalencias y hechos del escenario.

**Bundle de reproducibilidad.** Conjunto de informe, evidencia, manifiestos y versiones que permite repetir una ejecución.

## C

**Competencia.** Modalidad que atribuye a un órgano la capacidad jurídica de decidir o actuar sobre una materia.

**Condición de aplicación.** Requisito adicional que debe cumplirse para que el supuesto active la consecuencia.

**Consistencia.** Propiedad de un sistema formal que admite al menos un modelo. No equivale a corrección jurídica.

**Contraejemplo.** Escenario concreto que satisface las condiciones y muestra la consecuencia problemática. Debe poder reconstruirse.

**Core insatisfacible (unsat core).** Subconjunto de aserciones que ya es inconsistente por sí mismo. Sirve para localizar las disposiciones implicadas.

## D

**Derecho (modalidad).** Posición jurídica que habilita a exigir o recibir una conducta o prestación. Se distingue de permiso y de facultad.

**Derogación.** Efecto por el que una disposición pierde vigencia por otra posterior. Se modela como relación explícita.

**Derrotabilidad.** Propiedad por la que una regla puede ceder ante una excepción o una regla prevalente sin dejar de ser válida.

**Disposición.** Unidad normativa identificable: artículo, apartado, letra, disposición adicional, etc.

## E

**Escenario.** Situación concreta o simbólica sobre la que se evalúan las reglas. En el piloto, elemento de un universo finito.

**Equivalencia normativa.** Dos disposiciones producen el mismo conjunto de consecuencias en el universo `Q`.

**Excepción.** Condición que desplaza la aplicación de una regla que, sin ella, se activaría. Se distingue de la condición negativa del supuesto.

**Exención.** Modalidad por la que una obligación no alcanza a un sujeto o supuesto.

## F

**Facultad.** Poder jurídico reconocido para realizar una conducta, con un régimen distinto del permiso simple.

**Fórmula.** Representación formal de un supuesto, consecuencia o relación. Debe estar vinculada al texto.

## H

**Hipótesis interpretativa.** Decisión de lectura necesaria para formalizar una disposición ambigua. Se registra con identificador y estado.

## I

**Implicación normativa.** Relación por la que una consecuencia se deriva necesariamente de una o varias disposiciones.

**Inclusión lógica.** El contenido de una disposición está contenido en lo que ya deriva del resto del sistema.

**Inoperancia.** Propiedad de una disposición que no puede activarse o cuya consecuencia nunca se observa en el modelo.

## J

**Jerarquía normativa.** Ordenación de normas por rango. Se usa para prevalencia y análisis, no para declarar invalidez automática.

## L

**Laguna formal.** Supuesto del universo `Q` que ninguna regla formalizada cubre.

**Laguna jurídica.** Vacío normativo que requiere calificación jurídica. El sistema solo puede señalarlo como posible, nunca declararlo.

**Lex posterior / lex specialis / lex superior.** Criterios de prevalencia temporal, de especialidad y jerárquica. Deben estar declarados o justificados.

## M

**Modalidad deóntica.** Tipo de posición normativa: obligación, prohibición, permiso, derecho, facultad, exención, sanción o competencia.

**Modelo (Z3).** Asignación de valores que satisface una fórmula. Se traduce a un escenario legible.

**Modo escenarios.** Estrategia del piloto que evalúa reglas sobre un universo finito de situaciones concretas.

**Modo simbólico.** Estrategia que conserva cuantificadores y propiedades generales, con límites de decisión.

**MSS (maximal satisfiable subset).** Subconjunto maximal consistente de aserciones. Ayuda a diagnosticar inconsistencias cuando no hay cores fiables.

## N

**Norma.** Documento normativo con rango y vigencia (ley, reglamento).

## O

**Obligación.** Modalidad que exige una conducta o estado.

## P

**Perfil de consecuencias.** Conjunto de consultas de `Q` que el sistema implica.

**Permiso.** Modalidad que autoriza una conducta sin imponerla. No se reduce automáticamente a ausencia de prohibición.

**Predicado.** Símbolo del vocabulario con aridad y tipos, definido y versionado.

**Prohibición.** Modalidad que veda una conducta o estado.

## Q

**Q (universo de consultas).** Conjunto finito y declarado de situaciones, modalidades y acciones sobre el que se mide redundancia y cobertura.

## R

**Redundancia lógica total.** Eliminar la disposición no cambia ninguna consecuencia en `Q`.

**Redundancia parcial.** Eliminar la disposición cambia solo una parte de su contenido propio.

**Regla.** Disposición traducida como guarda + consecuencia modal.

**Remisión.** Referencia de una disposición a otra para completar su contenido.

**Reiteración textual.** Similitud de redacción sin relación lógica demostrada. No es redundancia.

## S

**Sanción.** Consecuencia jurídica negativa vinculada a una infracción. Se modela como obligación de imponer, condicionada a la infracción.

**Satisfacibilidad (SAT).** Existencia de al menos un modelo para una fórmula.

**SMT-LIB.** Formato textual estándar de fórmulas para solvers.

**Sort.** Tipo del vocabulario formal (sujeto, vehículo, vía, situación, etc.).

**Supuesto de hecho.** Conjunto de condiciones que activa la consecuencia de una regla.

## T

**Trazabilidad.** Cadena navegable texto → disposición → hipótesis → fórmula → consulta → resultado → hallazgo.

## U

**UNSAT.** Ausencia de modelo: la fórmula es insatisfacible.

**Universo de situaciones (`U`).** Conjunto de escenarios usado para cobertura. Puede coincidir parcialmente con `Q`.

## V

**Validación.** Aprobación jurídica explícita de una formalización, que la habilita para análisis oficiales.

**Vigencia.** Intervalo temporal en el que una disposición es aplicable. Se modela con `valid_from` y `valid_to`.
