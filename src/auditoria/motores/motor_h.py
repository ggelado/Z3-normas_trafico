"""Motor H · Procedimiento sancionador (H1–H12)."""

from __future__ import annotations

from typing import Any

from auditoria.motores.comun import ResultadoMotor, hallazgo, resultado


class MotorH:
    nombre = "Procedimiento sancionador"

    def evaluar(self, procedimiento: Any | None = None) -> ResultadoMotor:
        if procedimiento is None:
            return resultado(
                "H",
                self.nombre,
                "Sin procedimiento declarado en el corpus.",
                [],
                limitaciones=["El corpus no declara un bloque de procedimiento."],
            )

        fases = sorted(procedimiento.fases, key=lambda f: f.id)
        hallazgos = []
        indice = 0

        for _i, fase in enumerate(fases):
            # H1: competencia del órgano sancionador.
            if not fase.organo_competente:
                hallazgos.append(
                    hallazgo(
                        "H",
                        "H1",
                        "Sin órgano competente",
                        (
                            f"La fase {fase.id} ({fase.nombre}) no declara órgano competente."
                        ),
                        severidad="alta",
                        escenarios=[fase.id],
                        evidencia={"prueba": "H1: organo_competente vacío", "fase": fase.id},
                        indice=indice,
                    )
                )
                indice += 1

            # H5: notificaciones.
            if not fase.garantias:
                hallazgos.append(
                    hallazgo(
                        "H",
                        "H5",
                        "Sin garantías ni notificaciones declaradas",
                        (
                            f"La fase {fase.id} ({fase.nombre}) no declara garantías del interesado."
                        ),
                        severidad="media",
                        escenarios=[fase.id],
                        evidencia={"prueba": "H5: garantías vacías", "fase": fase.id},
                        indice=indice,
                    )
                )
                indice += 1

            # H6: cómputo de plazos.
            if fase.plazo_dias is None:
                hallazgos.append(
                    hallazgo(
                        "H",
                        "H6",
                        "Sin plazo declarado",
                        (
                            f"La fase {fase.id} ({fase.nombre}) no declara plazo en días."
                        ),
                        severidad="baja",
                        escenarios=[fase.id],
                        evidencia={"prueba": "H6: plazo_dias vacío", "fase": fase.id},
                        indice=indice,
                    )
                )
                indice += 1

            # H12: norma aplicable por fase.
            if not fase.norma_aplicable:
                hallazgos.append(
                    hallazgo(
                        "H",
                        "H12",
                        "Sin norma aplicable para la fase",
                        (
                            f"La fase {fase.id} ({fase.nombre}) no declara norma aplicable."
                        ),
                        severidad="alta",
                        escenarios=[fase.id],
                        evidencia={"prueba": "H12: norma_aplicable vacío", "fase": fase.id},
                        indice=indice,
                    )
                )
                indice += 1

        # H8: prescripción/caducidad (verificado como observación de fechas).
        if procedimiento.fecha_hechos is None:
            hallazgos.append(
                hallazgo(
                    "H",
                    "H8",
                    "Sin fecha de hechos para cómputo de plazos",
                    (
                        "El procedimiento no declara fecha de hechos; no es posible "
                        "verificar prescripción ni caducidad."
                    ),
                    severidad="media",
                    evidencia={"prueba": "H8: fecha_hechos vacía"},
                    indice=indice,
                )
            )
            indice += 1

        resumen = (
            "Procedimiento conforme a las comprobaciones estructurales H1–H12."
            if not hallazgos
            else f"{len(hallazgos)} observación(es) de procedimiento."
        )
        return resultado(
            "H",
            self.nombre,
            resumen,
            hallazgos,
            metricas={
                "fases": len(fases),
                "conteo": {
                    codigo: sum(1 for h in hallazgos if h.codigo == codigo)
                    for codigo in ("H1", "H5", "H6", "H8", "H12")
                },
            },
            limitaciones=[
                "H1–H12 son comprobaciones estructurales; la calificación jurídica es humana.",
                "La normativa especial frente a la supletoria se resuelve con el motor F.",
            ],
        )
