"""Generación de informes de auditoría."""

from __future__ import annotations

from typing import Any

from auditoria.formal.base import BaseFormal
from auditoria.motores.comun import ResultadoMotor


class GeneradorInforme:
    """Construye un informe estructurado y reproducible a partir de los motores."""

    def __init__(self, base: BaseFormal, resultados: dict[str, ResultadoMotor]) -> None:
        self.base = base
        self.resultados = resultados

    def a_dict(self) -> dict[str, Any]:
        return {
            "run_id": self._run_id(),
            "corpus": self.base.corpus.nombre,
            "fecha_corte": str(self.base.fecha_corte),
            "fecha_hechos": str(self.base.fecha_hechos),
            "universo": {
                "escenarios": [e.id for e in self.base.escenarios],
                "total": len(self.base.escenarios),
            },
            "reglas": {
                "total": len(self.base.reglas),
                "vigentes": len(self.base.reglas_vigentes(self.base.fecha_corte)),
            },
            "motores": {
                ident: self._serializar(res) for ident, res in self.resultados.items()
            },
            "resumen": self._resumen(),
            "limitaciones_globales": [
                "Los resultados son relativos al universo Q y a las formalizaciones declaradas.",
                "Ningún hallazgo declara invalidez, nulidad ni derogación; son alertas de revisión.",
                "La ARCI es codificación administrativa: no tiene rango ni prevalece sobre la norma.",
                "La jerarquía clasifica y explica, pero no oculta incompatibilidades.",
                "Un unknown no se presenta como sat ni como unsat.",
            ],
        }

    def _run_id(self) -> str:
        import hashlib

        entradas = (
            self.base.corpus.nombre,
            str(self.base.fecha_corte),
            str(self.base.fecha_hechos),
            sorted(r.id for r in self.base.reglas),
            sorted(e.id for e in self.base.escenarios),
        )
        datos = "|".join(str(e) for e in entradas)
        return "sha256:" + hashlib.sha256(datos.encode("utf-8")).hexdigest()

    def _serializar(self, res: ResultadoMotor) -> dict[str, Any]:
        return {
            "motor": res.motor,
            "nombre": res.nombre,
            "ejecutado": res.ejecutado,
            "resumen": res.resumen,
            "hallazgos": [h.model_dump() for h in res.hallazgos],
            "metricas": res.metricas,
            "limitaciones": res.limitaciones,
            "error": res.error,
        }

    def _resumen(self) -> dict[str, Any]:
        return {
            "total_hallazgos": sum(len(r.hallazgos) for r in self.resultados.values()),
            "motores_ejecutados": sorted(self.resultados.keys()),
            "por_codigo": {
                identificador: {
                    codigo: sum(1 for h in res.hallazgos if h.codigo == codigo)
                    for codigo in sorted({h.codigo for h in res.hallazgos})
                }
                for identificador, res in self.resultados.items()
            },
        }

    def markdown(self) -> str:
        lineas = [
            "# Informe de auditoría normativa",
            "",
            f"- **run_id:** {self.a_dict()['run_id']}",
            f"- **Corpus:** {self.base.corpus.nombre}",
            f"- **Fecha de corte:** {self.base.fecha_corte}",
            f"- **Fecha de hechos:** {self.base.fecha_hechos}",
            f"- **Escenarios:** {len(self.base.escenarios)}",
            f"- **Reglas vigentes:** {len(self.base.reglas_vigentes(self.base.fecha_corte))}",
            "",
            "## Resumen por motor",
            "",
        ]
        for ident in sorted(self.resultados.keys()):
            res = self.resultados[ident]
            lineas.append(f"### {ident} · {res.nombre}")
            lineas.append(f"- {res.resumen}")
            lineas.append(f"- Hallazgos: {len(res.hallazgos)}")
            lineas.append("")
        lineas.append("## Limitaciones")
        for limitacion in self.a_dict()["limitaciones_globales"]:
            lineas.append(f"- {limitacion}")
        return "\n".join(lineas)


def generar_informe(
    base: BaseFormal, resultados: dict[str, ResultadoMotor]
) -> GeneradorInforme:
    return GeneradorInforme(base, resultados)
