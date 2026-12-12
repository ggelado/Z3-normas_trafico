# ADR-0006 · Análisis global incremental, sin comparación por parejas

- **Estado:** Propuesto
- **Fecha:** 2026-12-12
- **Decisores:** equipo del proyecto
- **Relacionados:** [04 · Motores](../04-motores-de-verificacion.md), [07 · Plan](../07-plan-de-ejecucion.md)

## Contexto

El plan exige evitar una estrategia ingenua de comparación por parejas. Con `n` disposiciones, comparar pares implica `O(n²)` comprobaciones y no responde a preguntas globales como la contribución de cada norma o la cobertura del sistema.

Además, las pruebas de redundancia deben comparar **consecuencias jurídicas relevantes**, no solo satisfacibilidad.

## Decisión

1. Construir **una única base formal** `F` y un universo `Q`.
2. Ejecutar un pipeline global:
   - satisfacibilidad;
   - perfil base;
   - perfil sin cada disposición (incremental);
   - inoperancia;
   - implicaciones;
   - cobertura;
   - jerarquía.
3. Usar `push`/`pop` y asserts nombrados para reutilizar el solver.
4. Diagnosticar con *unsat cores* y, cuando no sean fiables, con MSS.
5. Guiar las implicaciones colectivas por cores, no por enumeración de subconjuntos.
6. Ordenar reglas y consultas de forma determinista.
7. Fijar presupuesto de tiempo y número de consultas.
8. Prohibir la comparación por parejas como estrategia principal; puede usarse solo como análisis local complementario.

## Alternativas consideradas

| Alternativa | Motivo de descarte |
|---|---|
| Comparación por parejas | `O(n²)`, no global, no mide contribución |
| Recrear el solver por consulta | Coste innecesario |
| Solo satisfacibilidad | No detecta redundancia ni cambio de consecuencias |
| Enumerar todos los subconjuntos | Explosión combinatoria |
| Similitud textual | Prohibida por el plan |

## Consecuencias

### Positivas

- Análisis global coherente.
- Complejidad `O(n · |Q|)` en lugar de `O(n²)`.
- Contraejemplos y cores reutilizables.
- Métricas de contribución por disposición.

### Negativas / costes

- Dependencia de la calidad de `Q`.
- Los cores con cuantificadores pueden ser incompletos.
- El pipeline es más complejo de implementar y depurar.
- Requiere control de estado del solver.

## Criterios de revisión

- Si el pipeline no cabe en el presupuesto de tiempo.
- Si los cores no permiten localizar conflictos.
- Si la calidad de `Q` invalida las conclusiones de redundancia.
