"""Motor G · Infracciones, sanciones y correspondencia ARCI (G1–G10)."""

from __future__ import annotations

from typing import Any

from auditoria.motores.comun import ResultadoMotor, hallazgo, resultado


class MotorG:
    nombre = "Infracciones, sanciones y ARCI"

    def evaluar(self, corpus: Any) -> ResultadoMotor:
        infracciones = sorted(corpus.infracciones, key=lambda i: i.id)
        hallazgos = []
        indice = 0

        for infraccion in infracciones:
            # G1: tipificación legal (precepto_legal obligatorio).
            if not infraccion.precepto_legal:
                hallazgos.append(
                    hallazgo(
                        "G",
                        "G1",
                        "Sin precepto legal que tipifique",
                        (
                            f"{infraccion.id} (ARCI {infraccion.codigo_arci}) no vincula "
                            "un precepto legal que tipifique la conducta."
                        ),
                        severidad="alta",
                        disposiciones=[infraccion.id],
                        evidencia={
                            "prueba": "G1: precepto_legal vacío",
                            "codigo_arci": infraccion.codigo_arci,
                        },
                        indice=indice,
                    )
                )
                indice += 1
                continue

            # G2: descripción de la conducta.
            if not infraccion.conducta.descripcion:
                hallazgos.append(
                    hallazgo(
                        "G",
                        "G2",
                        "Sin descripción de conducta",
                        (
                            f"{infraccion.id} no describe la conducta vinculada al código ARCI."
                        ),
                        severidad="media",
                        disposiciones=[infraccion.id],
                        evidencia={"prueba": "G2: conducta.descripcion vacía"},
                        indice=indice,
                    )
                )
                indice += 1

            # G4: calificación válida.
            calificacion_valida = infraccion.calificacion in ("leve", "grave", "muy_grave")
            if not calificacion_valida:
                hallazgos.append(
                    hallazgo(
                        "G",
                        "G4",
                        "Calificación no válida",
                        (
                            f"{infraccion.id} tiene calificación '{infraccion.calificacion}'."
                        ),
                        severidad="media",
                        disposiciones=[infraccion.id],
                        evidencia={
                            "prueba": "G4: calificación fuera de enum",
                            "calificacion": infraccion.calificacion,
                        },
                        indice=indice,
                    )
                )
                indice += 1

            # G5: sanción con precepto.
            if not infraccion.sancion or not infraccion.sancion.precepto:
                hallazgos.append(
                    hallazgo(
                        "G",
                        "G5",
                        "Sin sanción ni precepto sancionador",
                        (
                            f"{infraccion.id} no declara sanción con precepto de aplicación."
                        ),
                        severidad="alta",
                        disposiciones=[infraccion.id],
                        evidencia={
                            "prueba": "G5: sanción sin precepto",
                            "sancion": infraccion.sancion.model_dump() if infraccion.sancion else None,
                        },
                        indice=indice,
                    )
                )
                indice += 1

            # G6: puntos con fundamento.
            if infraccion.perdida_puntos is not None and not infraccion.fundamento_puntos:
                hallazgos.append(
                    hallazgo(
                        "G",
                        "G6",
                        "Pérdida de puntos sin fundamento",
                        (
                            f"{infraccion.id} detrae puntos sin precepto que fundamente la pérdida."
                        ),
                        severidad="media",
                        disposiciones=[infraccion.id],
                        evidencia={
                            "prueba": "G6: perdida_puntos sin fundamento_puntos",
                            "perdida_puntos": infraccion.perdida_puntos,
                        },
                        indice=indice,
                    )
                )
                indice += 1

            # G8: código ARCI presente (estructura).
            if not infraccion.codigo_arci:
                hallazgos.append(
                    hallazgo(
                        "G",
                        "G8",
                        "Código ARCI ausente",
                        (
                            f"{infraccion.id} no declara código ARCI."
                        ),
                        severidad="media",
                        disposiciones=[infraccion.id],
                        evidencia={"prueba": "G8: codigo_arci vacío"},
                        indice=indice,
                    )
                )
                indice += 1

            # G10: versión ARCI declarada.
            if not infraccion.version_arci:
                hallazgos.append(
                    hallazgo(
                        "G",
                        "G10",
                        "Versión ARCI no declarada",
                        (
                            f"{infraccion.id} no declara la versión de la ARCI utilizada."
                        ),
                        severidad="baja",
                        disposiciones=[infraccion.id],
                        evidencia={"prueba": "G10: version_arci vacía"},
                        indice=indice,
                    )
                )
                indice += 1

        resumen = (
            "Sin discrepancias ARCI detectadas."
            if not hallazgos
            else f"{len(hallazgos)} discrepancia(s) de correspondencia ARCI–precepto."
        )
        return resultado(
            "G",
            self.nombre,
            resumen,
            hallazgos,
            metricas={
                "infracciones": len(infracciones),
                "conteo": {
                    codigo: sum(1 for h in hallazgos if h.codigo == codigo)
                    for codigo in ("G1", "G2", "G4", "G5", "G6", "G8", "G10")
                },
            },
            limitaciones=[
                "La ARCI es codificación administrativa: nunca prevalece sobre la norma.",
                "Una discrepancia ARCI–norma se reporta como discrepancia de codificación.",
                "G7 (desarrollo válido) se cubre con el motor F.",
            ],
        )
