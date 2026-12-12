"""Orquestación del análisis global: pipeline incremental con push/pop."""

from __future__ import annotations

from typing import Any, cast

from auditoria.formal.base import BaseFormal
from auditoria.motores import MOTORES_POR_ID
from auditoria.motores.comun import ResultadoMotor


class Pipeline:
    """Ejecuta todos los motores sobre una base formal y agrega resultados."""

    def __init__(self, base: BaseFormal) -> None:
        self.base = base
        self.resultados: dict[str, ResultadoMotor] = {}

    def ejecutar(self, motores: list[str] | None = None) -> dict[str, ResultadoMotor]:
        ids = motores or list(MOTORES_POR_ID.keys())
        for identificador in ids:
            if identificador not in MOTORES_POR_ID:
                raise ValueError(f"Motor desconocido: {identificador}")
            motor = cast(Any, MOTORES_POR_ID[identificador]())
            if identificador == "G":
                self.resultados[identificador] = motor.evaluar(self.base.corpus)
            elif identificador == "H":
                self.resultados[identificador] = motor.evaluar(
                    self.base.corpus.procedimiento
                )
            elif identificador == "I":
                self.resultados[identificador] = motor.evaluar(
                    self.base.corpus.conductores
                )
            elif identificador == "T":
                self.resultados[identificador] = motor.evaluar(
                    self.base, self.base.fecha_hechos
                )
            else:
                self.resultados[identificador] = motor.evaluar(self.base)
        return self.resultados

    def resumen(self) -> dict[str, object]:
        totales = {m: 0 for m in self.resultados}
        por_codigo: dict[str, dict[str, int]] = {}
        for ident, res in self.resultados.items():
            conteo = res.metricas.get("conteo", {}) if res.metricas else {}
            totales[ident] = len(res.hallazgos)
            por_codigo[ident] = {k: int(v) for k, v in conteo.items()}
        return {
            "motores_ejecutados": list(self.resultados.keys()),
            "hallazgos_por_motor": totales,
            "hallazgos_por_codigo": por_codigo,
        }


def ejecutar_pipeline(
    base: BaseFormal, motores: list[str] | None = None
) -> dict[str, ResultadoMotor]:
    return Pipeline(base).ejecutar(motores)
