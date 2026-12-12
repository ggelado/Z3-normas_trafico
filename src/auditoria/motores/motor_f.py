"""Motor F · Jerarquía, desarrollo y supletoriedad (alertas F1–F8 + J1–J6)."""

from __future__ import annotations

from auditoria.formal.base import BaseFormal
from auditoria.motores.comun import ResultadoMotor, hallazgo, resultado


class MotorF:
    nombre = "Jerarquía, desarrollo y supletoriedad"

    def evaluar(self, base: BaseFormal) -> ResultadoMotor:
        reglas = sorted(base.reglas_vigentes(base.fecha_corte), key=lambda r: r.id)
        hallazgos = []
        indice = 0

        for regla in reglas:
            dispositivo = regla.disposicion
            rango = dispositivo.norma.rango

            # F1: reglamento obliga/prohíbe donde la ley permite, sin habilitación.
            if rango == "reglamento" and dispositivo.modalidad in ("obligacion", "prohibicion"):
                habilitada = any(
                    r.tipo == "habilitacion" for r in dispositivo.relaciones
                )
                if not habilitada:
                    hallazgos.append(
                        hallazgo(
                            "F",
                            "F1",
                            "Posible exceso de potestad reglamentaria",
                            (
                                f"{dispositivo.id} ({rango}) impone {dispositivo.modalidad} "
                                "sin habilitación legal declarada."
                            ),
                            severidad="alta",
                            disposiciones=[dispositivo.id],
                            normas=[dispositivo.norma.id],
                            evidencia={
                                "prueba": "reglamento sin habilitación para obligación/prohibición",
                                "rango": rango,
                                "modalidad": dispositivo.modalidad,
                                "habilitaciones": [
                                    x.nota for x in dispositivo.relaciones if x.tipo == "habilitacion"
                                ],
                            },
                            indice=indice,
                        )
                    )
                    indice += 1

            # F3: reglamento regula materia sin habilitación.
            if rango == "reglamento" and not any(
                r.tipo in ("desarrollo", "habilitacion") for r in dispositivo.relaciones
            ):
                hallazgos.append(
                    hallazgo(
                        "F",
                        "F3",
                        "Posible invasión de reserva de ley",
                        (
                            f"{dispositivo.id} ({rango}) regula materia sin desarrollo ni "
                            "habilitación legal declarada."
                        ),
                        severidad="alta",
                        disposiciones=[dispositivo.id],
                        normas=[dispositivo.norma.id],
                        evidencia={
                            "prueba": "reglamento sin desarrollo/habilitación",
                            "rango": rango,
                        },
                        indice=indice,
                    )
                )
                indice += 1

            # F6: especialidad aparente sin relación declarada.
            tiene_especialidad = any(
                r.tipo == "especialidad" for r in dispositivo.relaciones
            )
            if dispositivo.modalidad != "ninguna" and not tiene_especialidad:
                hallazgos.append(
                    hallazgo(
                        "F",
                        "F6",
                        "Especialidad aparente sin relación declarada",
                        (
                            f"{dispositivo.id} no declara relación de especialidad ni "
                            "supletoriedad; revisar si coexiste con otra norma de distinto rango."
                        ),
                        severidad="baja",
                        disposiciones=[dispositivo.id],
                        normas=[dispositivo.norma.id],
                        evidencia={
                            "prueba": "falta de relación de especialidad/supletoriedad",
                            "relaciones": [
                                f"{r.tipo}:{r.destino}" for r in dispositivo.relaciones
                            ],
                        },
                        indice=indice,
                    )
                )
                indice += 1

        # Alertas J1–J6 del Módulo R (estructurales, no deductivas).
        for regla in reglas:
            dispositivo = regla.disposicion
            for relacion in dispositivo.relaciones:
                if relacion.tipo == "remision" and not relacion.fundamento:
                    hallazgos.append(
                        hallazgo(
                            "R",
                            "J6",
                            "Remisión sin fundamento declarado",
                            (
                                f"{dispositivo.id} remite a {relacion.destino} sin "
                                "fundamento ni versión declarada."
                            ),
                            severidad="media",
                            disposiciones=[dispositivo.id],
                            evidencia={
                                "prueba": "relación remisión sin fundamento",
                                "destino": relacion.destino,
                            },
                            indice=indice,
                        )
                    )
                    indice += 1

        resumen = (
            "Sin alertas de jerarquía detectadas."
            if not hallazgos
            else f"{len(hallazgos)} alerta(s) de jerarquía y supletoriedad."
        )
        return resultado(
            "F",
            self.nombre,
            resumen,
            hallazgos,
            metricas={
                "reglas": len(reglas),
                "conteo": {
                    codigo: sum(1 for h in hallazgos if h.codigo == codigo)
                    for codigo in ("F1", "F3", "F6", "J6")
                },
            },
            limitaciones=[
                "Las alertas F son revisiones, no declaraciones de invalidez.",
                "La ARCI no tiene rango y no genera alertas F.",
                "Rango y competencia son dimensiones distintas.",
            ],
        )
