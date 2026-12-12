"""Motor D · Implicaciones y soporte."""

from __future__ import annotations

from auditoria.formal.base import BaseFormal
from auditoria.motores.comun import ResultadoMotor, hallazgo, resultado


class MotorD:
    nombre = "Implicaciones y soporte"

    def evaluar(self, base: BaseFormal) -> ResultadoMotor:
        reglas = sorted(base.reglas_vigentes(base.fecha_corte), key=lambda r: r.id)
        hallazgos = []
        indice = 0

        # Implicación individual: Perfil(F) ⊨ (A_r → q) para cada q del perfil de r.
        for regla in reglas:
            dispositivo = regla.disposicion
            perfil_r = base.perfil_regla(regla, base.fecha_corte)
            if not perfil_r.consecuencias:
                continue

            propias = set(perfil_r.consecuencias)
            # Implicación colectiva: el resto del corpus implica cada consecuencia.
            implicadas_colectivamente = set(
                base.perfil(base.fecha_corte, omitir=[regla.id]).consecuencias
            )

            if propias <= implicadas_colectivamente:
                hallazgos.append(
                    hallazgo(
                        "D",
                        "implicacion_individual",
                        "Implicación individual",
                        (
                            f"{dispositivo.id} no añade consecuencias nuevas en Q: "
                            "todo lo que exige ya se deriva del resto del corpus."
                        ),
                        severidad="informativa",
                        disposiciones=[dispositivo.id],
                        escenarios=sorted({c[0] for c in propias}),
                        evidencia={
                            "consecuencias": sorted(propias),
                            "implicadas_por_resto": sorted(implicadas_colectivamente),
                            "fuerza": "individual",
                        },
                        indice=indice,
                    )
                )
            else:
                nuevas = propias - implicadas_colectivamente
                hallazgos.append(
                    hallazgo(
                        "D",
                        "aporte_individual",
                        "Aporte individual",
                        (
                            f"{dispositivo.id} aporta {len(nuevas)} consecuencia(s) "
                            "que el resto del corpus no deriva en Q."
                        ),
                        severidad="baja",
                        disposiciones=[dispositivo.id],
                        escenarios=sorted({c[0] for c in nuevas}),
                        evidencia={
                            "consecuencias_nuevas": sorted(nuevas),
                            "consecuencias_totales": sorted(propias),
                            "fuerza": "individual",
                        },
                        indice=indice,
                    )
                )
            indice += 1

        # Implicación colectiva mínima: conjunto mínimo de soporte para cada
        # consecuencia observada (heurística por eliminación).
        perfil_base = base.perfil(base.fecha_corte)
        for consecuencia in sorted(perfil_base.consecuencias):
            escenario_id, modalidad, accion = consecuencia
            reglas_implicadas = [
                r.id
                for r in reglas
                if any(
                    c == consecuencia for c in base.perfil_regla(r, base.fecha_corte).consecuencias
                )
            ]
            if len(reglas_implicadas) > 1:
                hallazgos.append(
                    hallazgo(
                        "D",
                        "soporte_colectivo",
                        "Soporte colectivo mínimo",
                        (
                            f"La consecuencia ({escenario_id}, {modalidad}, {accion}) "
                            f"es soportada por {len(reglas_implicadas)} disposición(es): "
                            f"{', '.join(reglas_implicadas)}."
                        ),
                        severidad="informativa",
                        disposiciones=reglas_implicadas,
                        escenarios=[escenario_id],
                        evidencia={
                            "consecuencia": [escenario_id, modalidad, accion],
                            "soporte": reglas_implicadas,
                            "fuerza": "colectiva",
                        },
                        indice=indice,
                    )
                )
                indice += 1

        resumen = (
            "Todas las consecuencias tienen soporte explícito."
            if hallazgos
            else "Sin consecuencias observadas en Q."
        )
        return resultado(
            "D",
            self.nombre,
            resumen,
            hallazgos,
            metricas={
                "reglas": len(reglas),
                "consecuencias_base": len(perfil_base.consecuencias),
                "conteo": {
                    codigo: sum(1 for h in hallazgos if h.codigo == codigo)
                    for codigo in ("implicacion_individual", "aporte_individual", "soporte_colectivo")
                },
            },
            limitaciones=[
                "El núcleo mínimo exacto requiere búsqueda combinatoria; aquí se reporta el soporte directo.",
                "El resultado es relativo a Q y al vocabulario.",
            ],
        )
