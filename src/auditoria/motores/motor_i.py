"""Motor I · Conductores y autorizaciones (I1–I10)."""

from __future__ import annotations

from typing import Any

from auditoria.motores.comun import ResultadoMotor, hallazgo, resultado


class MotorI:
    nombre = "Conductores y autorizaciones"

    def evaluar(self, conductores: Any | None = None) -> ResultadoMotor:
        if conductores is None:
            return resultado(
                "I",
                self.nombre,
                "Sin datos de conductores declarados en el corpus.",
                [],
                limitaciones=["El corpus no declara un bloque de conductores."],
            )

        autorizaciones = sorted(
            conductores.autorizaciones, key=lambda a: a.id
        )
        requisitos = sorted(
            conductores.requisitos, key=lambda r: r.id
        )
        hallazgos = []
        indice = 0

        for autorizacion in autorizaciones:
            # I3: vigencia y prórrogas.
            if autorizacion.estado not in ("vigente", "prorrogada", "solicitada", "expedida"):
                hallazgos.append(
                    hallazgo(
                        "I",
                        "I3",
                        "Estado de autorización fuera de modelo",
                        (
                            f"{autorizacion.id} tiene estado '{autorizacion.estado}' no contemplado."
                        ),
                        severidad="media",
                        escenarios=[autorizacion.id],
                        evidencia={"prueba": "I3: estado fuera de modelo", "estado": autorizacion.estado},
                        indice=indice,
                    )
                )
                indice += 1

            # I5: suspensión y pérdida de vigencia.
            if autorizacion.estado in ("suspendida", "perdida_vigencia", "nula"):
                hallazgos.append(
                    hallazgo(
                        "I",
                        "I5",
                        "Autorización sin vigencia",
                        (
                            f"{autorizacion.id} está {autorizacion.estado}; revisar causa y procedimiento."
                        ),
                        severidad="alta",
                        escenarios=[autorizacion.id],
                        evidencia={"prueba": "I5: estado sin vigencia", "estado": autorizacion.estado},
                        indice=indice,
                    )
                )
                indice += 1

            # I8: relación con infracciones y puntos.
            if autorizacion.puntos is not None and autorizacion.puntos < 0:
                hallazgos.append(
                    hallazgo(
                        "I",
                        "I8",
                        "Puntos negativos",
                        (
                            f"{autorizacion.id} declara {autorizacion.puntos} puntos (valor negativo)."
                        ),
                        severidad="baja",
                        escenarios=[autorizacion.id],
                        evidencia={"prueba": "I8: puntos negativos", "puntos": autorizacion.puntos},
                        indice=indice,
                    )
                )
                indice += 1

        for requisito in requisitos:
            # I2: condiciones de obtención.
            if not requisito.descripcion:
                hallazgos.append(
                    hallazgo(
                        "I",
                        "I2",
                        "Requisito sin descripción",
                        (
                            f"{requisito.id} no declara descripción de la condición de obtención."
                        ),
                        severidad="baja",
                        evidencia={"prueba": "I2: descripcion vacía", "requisito": requisito.id},
                        indice=indice,
                    )
                )
                indice += 1

            # I1: correspondencia requisitos legales/reglamentarios.
            if requisito.obligatorio and not requisito.norma_legal:
                hallazgos.append(
                    hallazgo(
                        "I",
                        "I1",
                        "Requisito obligatorio sin norma legal",
                        (
                            f"{requisito.id} es obligatorio pero no cita norma legal de origen."
                        ),
                        severidad="media",
                        evidencia={"prueba": "I1: norma_legal vacía", "requisito": requisito.id},
                        indice=indice,
                    )
                )
                indice += 1

        resumen = (
            "Sin observaciones de conductores y autorizaciones."
            if not hallazgos
            else f"{len(hallazgos)} observación(es) de conductores."
        )
        return resultado(
            "I",
            self.nombre,
            resumen,
            hallazgos,
            metricas={
                "autorizaciones": len(autorizaciones),
                "requisitos": len(requisitos),
                "conteo": {
                    codigo: sum(1 for h in hallazgos if h.codigo == codigo)
                    for codigo in ("I1", "I2", "I3", "I5", "I8")
                },
            },
            limitaciones=[
                "Los estados de autorización siguen el modelo "
                + "solicitada → expedida → vigente → prorrogada / suspendida / "
                + "pérdida de vigencia / nula.",
                "Las alertas son de revisión, nunca declaración de nulidad.",
            ],
        )
