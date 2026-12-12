"""Motor B · Redundancia y prueba de eliminación."""

from __future__ import annotations

from auditoria.formal.base import BaseFormal, Perfil
from auditoria.motores.comun import ResultadoMotor, hallazgo, resultado


class MotorB:
    nombre = "Redundancia y aporte"

    def evaluar(self, base: BaseFormal) -> ResultadoMotor:
        perfil_base = base.perfil(base.fecha_corte)
        reglas = sorted(base.reglas_vigentes(base.fecha_corte), key=lambda r: r.id)
        cons: dict[str, Perfil] = {r.id: base.perfil_regla(r, base.fecha_corte) for r in reglas}
        aportes: dict[str, set[tuple[str, str, str]]] = {}
        for regla in reglas:
            perfil_sin = base.perfil(
                base.fecha_corte, omitir=[regla.id]
            )
            aportes[regla.id] = perfil_base.diferencia_simetrica(perfil_sin)

        hallazgos = []
        indice = 0
        for regla in reglas:
            aporte = aportes[regla.id]
            propio = set(cons[regla.id].consecuencias)
            sin_regla = set(
                base.perfil(base.fecha_corte, omitir=[regla.id]).consecuencias
            )
            anade_al_retirar = aporte - propio

            if not aporte and propio:
                codigo = "redundancia_total"
                titulo = "Redundancia lógica total"
                descripcion = (
                    f"Retirar {regla.id} no cambia ninguna consecuencia en Q. "
                    "Puede cumplir una función jurídica (publicidad, remisión, "
                    "garantía) que el motor no evalúa: la calificación es humana."
                )
                severidad = "media"
            elif propio and propio <= sin_regla:
                codigo = "inclusion_logica"
                titulo = "Inclusión lógica"
                descripcion = (
                    f"Todas las consecuencias de {regla.id} se derivan también "
                    "del resto del corpus en Q."
                )
                severidad = "baja"
            elif anade_al_retirar:
                codigo = "no_monotona"
                titulo = "Retirada no monótona"
                descripcion = (
                    f"Retirar {regla.id} añade consecuencias en Q: la regla "
                    "desplazaba o exceptuaba a otras. El aporte se calcula por "
                    "diferencia simétrica."
                )
                severidad = "media"
            elif aporte and propio and aporte < propio:
                codigo = "redundancia_parcial"
                titulo = "Redundancia parcial"
                descripcion = (
                    f"Parte del contenido de {regla.id} ya está cubierto por el "
                    "resto del corpus en Q; conserva un aporte propio."
                )
                severidad = "baja"
            else:
                continue

            hallazgos.append(
                hallazgo(
                    "B",
                    codigo,
                    titulo,
                    descripcion,
                    severidad=severidad,  # type: ignore[arg-type]
                    disposiciones=[regla.id],
                    escenarios=sorted({c[0] for c in aporte}),
                    evidencia={
                        "consecuencias_propias": sorted(propio),
                        "aporte": sorted(aporte),
                        "consecuencias_sin_regla": sorted(sin_regla),
                        "anade_al_retirar": sorted(anade_al_retirar),
                    },
                    indice=indice,
                )
            )
            indice += 1

        # Equivalencia normativa entre pares con el mismo perfil no vacío.
        por_perfil: dict[frozenset[tuple[str, str, str]], list[str]] = {}
        for regla in reglas:
            clave = cons[regla.id].consecuencias
            if clave:
                por_perfil.setdefault(clave, []).append(regla.id)
        equivalencias = 0
        for ids in sorted(por_perfil.values()):
            if len(ids) < 2:
                continue
            equivalencias += 1
            hallazgos.append(
                hallazgo(
                    "B",
                    "equivalencia_normativa",
                    "Equivalencia normativa en Q",
                    (
                        "Las disposiciones "
                        + ", ".join(ids)
                        + " producen exactamente las mismas consecuencias en Q. "
                        "Es una observación lógica; la equivalencia jurídica no se deduce."
                    ),
                    severidad="informativa",
                    disposiciones=ids,
                    evidencia={"consecuencias": sorted(cons[ids[0]].consecuencias)},
                    indice=indice,
                )
            )
            indice += 1

        totales = sum(1 for h in hallazgos if h.codigo == "redundancia_total")
        resumen = (
            "Sin redundancias lógicas totales detectadas en Q."
            if not totales
            else f"{totales} disposición(es) sin aporte lógico en Q."
        )
        return resultado(
            "B",
            self.nombre,
            resumen,
            hallazgos,
            metricas={
                "reglas": len(reglas),
                "consecuencias_base": len(perfil_base),
                "equivalencias": equivalencias,
                "conteo": {
                    codigo: sum(1 for h in hallazgos if h.codigo == codigo)
                    for codigo in (
                        "redundancia_total",
                        "redundancia_parcial",
                        "inclusion_logica",
                        "equivalencia_normativa",
                        "no_monotona",
                    )
                },
            },
            limitaciones=[
                "El resultado es relativo a Q y al vocabulario.",
                "La ausencia de aporte lógico no demuestra ausencia de función jurídica.",
                "No se concluye por similitud textual.",
            ],
        )
