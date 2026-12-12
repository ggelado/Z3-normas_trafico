"""Tipos comunes de los motores: hallazgos, evidencia y resultados."""

from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field

Severidad = Literal["informativa", "baja", "media", "alta"]
EstadoRevisionHumana = Literal["pendiente", "revisada", "validada", "descartada"]


class BaseMotor(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Hallazgo(BaseMotor):
    """Unidad de evidencia producida por un motor.

    Ningún hallazgo declara invalidez, nulidad ni derogación: son alertas de
    revisión con su evidencia y su mecanismo, cuando existe.
    """

    id: str
    motor: str
    codigo: str
    titulo: str
    descripcion: str
    severidad: Severidad = "media"
    disposiciones: list[str] = Field(default_factory=list)
    normas: list[str] = Field(default_factory=list)
    escenarios: list[str] = Field(default_factory=list)
    evidencia: dict[str, Any] = Field(default_factory=dict)
    mecanismo_prevalencia: str | None = None
    requiere_revision_humana: bool = True
    estado_revision: EstadoRevisionHumana = "pendiente"


class ResultadoMotor(BaseMotor):
    motor: str
    nombre: str
    ejecutado: bool = True
    resumen: str
    hallazgos: list[Hallazgo] = Field(default_factory=list)
    metricas: dict[str, Any] = Field(default_factory=dict)
    limitaciones: list[str] = Field(default_factory=list)
    error: str | None = None

    def contar(self, codigo: str) -> int:
        return sum(1 for h in self.hallazgos if h.codigo == codigo)

    def codigos(self) -> list[str]:
        return sorted({h.codigo for h in self.hallazgos})


def hallazgo(
    motor: str,
    codigo: str,
    titulo: str,
    descripcion: str,
    *,
    severidad: Severidad = "media",
    disposiciones: list[str] | None = None,
    normas: list[str] | None = None,
    escenarios: list[str] | None = None,
    evidencia: dict[str, Any] | None = None,
    mecanismo_prevalencia: str | None = None,
    indice: int = 0,
) -> Hallazgo:
    identificador = f"{motor}-{codigo}-{indice + 1:03d}"
    return Hallazgo(
        id=identificador,
        motor=motor,
        codigo=codigo,
        titulo=titulo,
        descripcion=descripcion,
        severidad=severidad,
        disposiciones=sorted(disposiciones or []),
        normas=sorted(normas or []),
        escenarios=sorted(escenarios or []),
        evidencia=evidencia or {},
        mecanismo_prevalencia=mecanismo_prevalencia,
    )


def resultado(
    motor: str,
    nombre: str,
    resumen: str,
    hallazgos: list[Hallazgo],
    *,
    metricas: dict[str, Any] | None = None,
    limitaciones: list[str] | None = None,
) -> ResultadoMotor:
    return ResultadoMotor(
        motor=motor,
        nombre=nombre,
        resumen=resumen,
        hallazgos=hallazgos,
        metricas=metricas or {},
        limitaciones=limitaciones or [],
    )
