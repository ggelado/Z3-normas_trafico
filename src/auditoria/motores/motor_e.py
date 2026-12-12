"""Motor E · Cobertura del universo."""

from __future__ import annotations

from auditoria.formal.base import BaseFormal
from auditoria.motores.comun import ResultadoMotor, hallazgo, resultado


class MotorE:
    nombre = "Cobertura del universo"

    def evaluar(self, base: BaseFormal) -> ResultadoMotor:
        escenarios = sorted(base.escenarios, key=lambda e: e.id)
        hallazgos = []
        indice = 0

        cubiertos: set[str] = set()
        vacios: set[str] = set()

        for escenario in escenarios:
            aplicables = base.aplicables(escenario, base.fecha_corte)
            si_consecuencia = [
                r.id for r in aplicables if r.acciones
            ]
            if si_consecuencia:
                cubiertos.add(escenario.id)
            else:
                vacios.add(escenario.id)

        for indice, escenario_id in enumerate(sorted(vacios)):
            hallazgos.append(
                hallazgo(
                    "E",
                    "laguna_cobertura",
                    "Sin consecuencia normativa",
                    (
                        f"El escenario {escenario_id} no activa ninguna disposición "
                        "con consecuencia observable en Q."
                    ),
                    severidad="media",
                    escenarios=[escenario_id],
                    evidencia={
                        "prueba": "¬∃ r : A_r(s) ∧ K_r(s) ≠ ∅",
                        "escenario": escenario_id,
                    },
                    indice=indice,
                )
            )

        total = len(escenarios)
        cubierto_total = len(cubiertos)
        lagunas = total - cubierto_total
        resumen = (
            f"Cobertura {cubierto_total}/{total} escenarios ({lagunas} sin consecuencia)."
            if total
            else "Universo vacío."
        )
        return resultado(
            "E",
            self.nombre,
            resumen,
            hallazgos,
            metricas={
                "escenarios_total": total,
                "escenarios_cubiertos": cubierto_total,
                "escenarios_sin_cobertura": lagunas,
                "porcentaje_cubierto": round(cubierto_total / total * 100, 2) if total else 0.0,
            },
            limitaciones=[
                "La cobertura es relativa al universo Q declarado.",
                "Un 100 % no demuestra que la ley regule todo.",
                "Un escenario sin cobertura puede ser un defecto del modelo o del catálogo.",
            ],
        )
