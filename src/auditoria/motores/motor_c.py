"""Motor C · Inoperancia e imposibilidad (IN1–IN6)."""

from __future__ import annotations

from auditoria.formal.base import BaseFormal
from auditoria.modelo.entidades import Disposicion
from auditoria.motores.comun import ResultadoMotor, hallazgo, resultado


class MotorC:
    nombre = "Inoperancia e imposibilidad"

    def evaluar(self, base: BaseFormal) -> ResultadoMotor:
        reglas = sorted(base.reglas_vigentes(base.fecha_corte), key=lambda r: r.id)
        hallazgos = []
        indice = 0

        for regla in reglas:
            dispositivo = regla.disposicion

            # IN1: supuesto y excepciones se contradicen (guardas insatisfacibles).
            if not base.guarda_satisfacible(dispositivo):
                hallazgos.append(
                    hallazgo(
                        "C",
                        "IN1",
                        "Supuesto e excepciones se contradicen",
                        (
                            f"{dispositivo.id} no puede activarse: su supuesto y "
                            "sus excepciones son mutuamente incompatibles."
                        ),
                        severidad="alta",
                        disposiciones=[dispositivo.id],
                        escenarios=sorted({e.id for e in base.escenarios}),
                        evidencia={
                            "prueba": "UNSAT(guarda)",
                            "supuesto": dispositivo.supuesto.descripcion,
                            "excepciones": [e.descripcion for e in dispositivo.excepciones],
                        },
                        indice=indice,
                    )
                )
                indice += 1
                continue

            # IN2: el resto del modelo impide su activación en cualquier escenario.
            activable = any(regla.aplicable(e) for e in base.escenarios)
            if not activable:
                hallazgos.append(
                    hallazgo(
                        "C",
                        "IN2",
                        "Bloqueada por el resto del modelo",
                        (
                            f"{dispositivo.id} es teóricamente activable pero el "
                            "resto del corpus impide su activación en todos los "
                            "escenarios de Q."
                        ),
                        severidad="media",
                        disposiciones=[dispositivo.id],
                        escenarios=sorted({e.id for e in base.escenarios}),
                        evidencia={
                            "prueba": "UNSAT(F ∧ A_r)",
                            "supuesto": dispositivo.supuesto.descripcion,
                        },
                        indice=indice,
                    )
                )
                indice += 1
                continue

            # IN3: las excepciones absorben la regla (ningún escenario sobrevive a las excepciones).
            if base.supuesto_absorbido(dispositivo):
                hallazgos.append(
                    hallazgo(
                        "C",
                        "IN3",
                        "Absorción por excepciones",
                        (
                            f"{dispositivo.id}: las excepciones absorben el supuesto "
                            "en todos los escenarios de Q; la consecuencia nunca se observa."
                        ),
                        severidad="media",
                        disposiciones=[dispositivo.id],
                        escenarios=sorted({e.id for e in base.escenarios}),
                        evidencia={
                            "prueba": "UNSAT(supuesto ∧ ¬excepcion)",
                            "supuesto": dispositivo.supuesto.descripcion,
                            "excepciones": [e.descripcion for e in dispositivo.excepciones],
                        },
                        indice=indice,
                    )
                )
                indice += 1
                continue

            # IN4: no hay escenario de activación en Q.
            activables = [
                e.id for e in base.escenarios if regla.aplicable(e)
            ]
            if not activables:
                hallazgos.append(
                    hallazgo(
                        "C",
                        "IN4",
                        "Sin escenario de activación en Q",
                        (
                            f"{dispositivo.id} no se activa en ningún escenario del "
                            "universo Q. Puede ser un defecto del modelo o del catálogo."
                        ),
                        severidad="baja",
                        disposiciones=[dispositivo.id],
                        escenarios=[],
                        evidencia={
                            "prueba": "¬∃ s ∈ Q : A_r(s)",
                            "supuesto": dispositivo.supuesto.descripcion,
                        },
                        indice=indice,
                    )
                )
                indice += 1
                continue

            # IN5: siempre desplazada por prevalencia.
            desplazante = _otra_desplazante(base, dispositivo)
            if desplazante is not None:
                mecanismo = base.mecanismo_prevalencia(dispositivo, desplazante)
                if mecanismo:
                    hallazgos.append(
                        hallazgo(
                            "C",
                            "IN5",
                            "Desplazada sistemáticamente por prevalencia",
                            (
                                f"{dispositivo.id} es activable pero siempre es vencida por "
                                "una norma superior o especial: {mecanismo}."
                            ),
                            severidad="media",
                            disposiciones=[dispositivo.id],
                            escenarios=activables,
                            evidencia={
                                "prueba": "siempre desplazada",
                                "mecanismo_prevalencia": mecanismo,
                                "escenarios_activables": activables,
                            },
                            mecanismo_prevalencia=mecanismo,
                            indice=indice,
                        )
                    )
                    indice += 1
                    continue

            # IN6: activable pero consecuencia vacía.
            if not regla.acciones:
                hallazgos.append(
                    hallazgo(
                        "C",
                        "IN6",
                        "Consecuencia vacía",
                        (
                            f"{dispositivo.id} es activable pero no declara una acción "
                            "ni una consecuencia deóntica observable."
                        ),
                        severidad="baja",
                        disposiciones=[dispositivo.id],
                        escenarios=activables,
                        evidencia={
                            "prueba": "A_r activable y K_r = ∅",
                            "accion": None,
                        },
                        indice=indice,
                    )
                )
                indice += 1
                continue

        resumen = (
            "Sin inoperancias detectadas."
            if not hallazgos
            else f"{len(hallazgos)} disposición(es) con inoperancia en Q."
        )
        conteo = {
            codigo: sum(1 for h in hallazgos if h.codigo == codigo)
            for codigo in ("IN1", "IN2", "IN3", "IN4", "IN5", "IN6")
        }
        return resultado(
            "C",
            self.nombre,
            resumen,
            hallazgos,
            metricas={
                "reglas": len(reglas),
                "conteo": conteo,
            },
            limitaciones=[
                "El resultado es relativo a Q y a las formalizaciones de guardas.",
                "IN5 no es inoperancia lógica pura, sino desplazamiento sistemático.",
                "IN4 puede ser un defecto del catálogo de escenarios, no de la norma.",
            ],
        )


def _otra_desplazante(base: BaseFormal, dispositivo: Disposicion) -> Disposicion | None:
    """Busca una disposición que desplace a la dada, para reportar el mecanismo."""
    for otra in base.reglas_vigentes(base.fecha_corte):
        if otra.id == dispositivo.id:
            continue
        mecanismo = base.mecanismo_prevalencia(dispositivo, otra.disposicion)
        if mecanismo:
            return otra.disposicion
    return None
