"""Motor T · Temporalidad y remisiones (T1–T10)."""

from __future__ import annotations

from datetime import date
from typing import Any

from auditoria.motores.comun import ResultadoMotor, hallazgo, resultado


class MotorT:
    nombre = "Temporalidad y remisiones"

    def evaluar(self, base: Any, fecha_hechos: date | None = None) -> ResultadoMotor:
        fecha_hechos = fecha_hechos or base.fecha_hechos
        reglas = sorted(base.reglas_vigentes(base.fecha_corte), key=lambda r: r.id)
        hallazgos = []
        indice = 0

        for regla in reglas:
            dispositivo = regla.disposicion
            version = dispositivo.version

            # T1: versión aplicable única.
            if not version.version_id:
                hallazgos.append(
                    hallazgo(
                        "T",
                        "T1",
                        "Sin identificador de versión",
                        (
                            f"{dispositivo.id} no declara version_id."
                        ),
                        severidad="media",
                        disposiciones=[dispositivo.id],
                        evidencia={"prueba": "T1: version_id vacío"},
                        indice=indice,
                    )
                )
                indice += 1
                continue

            # T2: intervalo [valid_from, valid_to) correcto.
            if version.valid_to is not None and version.valid_to <= version.valid_from:
                hallazgos.append(
                    hallazgo(
                        "T",
                        "T2",
                        "Intervalo de vigencia inválido",
                        (
                            f"{dispositivo.id}: valid_to no es posterior a valid_from."
                        ),
                        severidad="alta",
                        disposiciones=[dispositivo.id],
                        evidencia={
                            "prueba": "T2: intervalo inválido",
                            "valid_from": str(version.valid_from),
                            "valid_to": str(version.valid_to),
                        },
                        indice=indice,
                    )
                )
                indice += 1

            # T3: vacatio legis / entrada en vigor.
            if version.entrada_vigor is None and version.publicacion is not None:
                hallazgos.append(
                    hallazgo(
                        "T",
                        "T3",
                        "Sin entrada en vigor declarada",
                        (
                            f"{dispositivo.id} tiene publicación pero no entrada en vigor."
                        ),
                        severidad="baja",
                        disposiciones=[dispositivo.id],
                        evidencia={"prueba": "T3: entrada_vigor vacía"},
                        indice=indice,
                    )
                )
                indice += 1

            # T8: coherencia fecha de corte y fecha de hechos.
            if fecha_hechos and dispositivo.vigente_en(base.fecha_corte) and not dispositivo.vigente_en(fecha_hechos):
                hallazgos.append(
                    hallazgo(
                        "T",
                        "T8",
                        "Disposición no vigente en la fecha de los hechos",
                        (
                            f"{dispositivo.id} está vigente en la fecha de corte pero no en la fecha de hechos."
                        ),
                        severidad="alta",
                        disposiciones=[dispositivo.id],
                        escenarios=[],
                        evidencia={
                            "prueba": "T8: vigente en corte y no en hechos",
                            "fecha_corte": str(base.fecha_corte),
                            "fecha_hechos": str(fecha_hechos),
                        },
                        indice=indice,
                    )
                )
                indice += 1

        # T9: aplicación temporal en materia sancionadora.
        sancionadoras = [
            r.id for r in reglas if r.disposicion.modalidad == "sancion"
        ]
        if sancionadoras and fecha_hechos:
            hallazgos.append(
                hallazgo(
                    "T",
                    "T9",
                    "Revisar aplicación temporal sancionadora",
                    (
                        f"{len(sancionadoras)} disposición(es) sancionadora(s) "
                        "requieren comprobar la norma aplicable a la fecha de los hechos."
                    ),
                    severidad="informativa",
                    disposiciones=sancionadoras,
                    evidencia={
                        "prueba": "T9: disposiciones sancionadoras presentes",
                        "fecha_hechos": str(fecha_hechos),
                        "disposiciones": sancionadoras,
                    },
                    indice=indice,
                )
            )
            indice += 1

        resumen = (
            "Sin observaciones de temporalidad."
            if not hallazgos
            else f"{len(hallazgos)} observación(es) de temporalidad y versiones."
        )
        return resultado(
            "T",
            self.nombre,
            resumen,
            hallazgos,
            metricas={
                "reglas": len(reglas),
                "fecha_corte": str(base.fecha_corte),
                "fecha_hechos": str(fecha_hechos),
                "conteo": {
                    codigo: sum(1 for h in hallazgos if h.codigo == codigo)
                    for codigo in ("T1", "T2", "T3", "T8", "T9")
                },
            },
            limitaciones=[
                "T10 (snapshot y versión usados en el informe) se cubre en el informe del pipeline.",
                "T5–T7 (remisiones) requieren grafo de relaciones; aquí se valida estructura.",
            ],
        )
