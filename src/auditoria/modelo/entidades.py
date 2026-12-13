"""Entidades del dominio: norma, disposición, infracción, relaciones y escenarios."""

from __future__ import annotations

from datetime import date
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from auditoria.modelo.formula import Formula

Rango = Literal[
    "constitucional",
    "ley",
    "reglamento",
    "ley_autonomica",
    "reglamento_autonomico",
    "local",
    "ue_originario",
    "ue_derivado",
    "internacional",
]

Modalidad = Literal[
    "obligacion",
    "prohibicion",
    "permiso",
    "derecho",
    "facultad",
    "exencion",
    "sancion",
    "competencia",
    "ninguna",
]

EstadoRevision = Literal["borrador", "propuesta_ia", "revisada", "validada", "obsoleta"]
Calificacion = Literal["leve", "grave", "muy_grave"]
TipoRelacion = Literal[
    "remision",
    "derogacion",
    "excepcion_de",
    "especialidad",
    "desarrollo",
    "complemento",
    "supletoriedad",
    "habilitacion",
    "modificacion",
    "desplazamiento",
    "aplicacion_temporal",
    "correspondencia_codificacion",
    "concordancia",
]


class Base(BaseModel):
    model_config = ConfigDict(extra="forbid", populate_by_name=True)


class Trazabilidad(Base):
    fuente: str
    url: str
    fecha_consulta: date
    fragmento: str
    hash_texto: str

    @field_validator("hash_texto")
    @classmethod
    def _hash_sha256(cls, valor: str) -> str:
        if not valor.startswith("sha256:") or len(valor) != 71:
            raise ValueError("hash_texto debe ser 'sha256:' + 64 hex")
        int(valor[7:], 16)
        return valor


class Version(Base):
    version_id: str
    publicacion: date | None = None
    entrada_vigor: date | None = None
    modificacion: date | None = None
    derogacion: date | None = None
    valid_from: date
    valid_to: date | None = None
    modificada_por: list[str] = Field(default_factory=list)

    @field_validator("valid_to")
    @classmethod
    def _intervalo(cls, valor: date | None, info: Any) -> date | None:
        desde = info.data.get("valid_from")
        if valor is not None and desde is not None and valor <= desde:
            raise ValueError("valid_to debe ser posterior a valid_from")
        return valor


class NormaRef(Base):
    id: str
    titulo: str
    rango: Rango
    naturaleza_juridica: str | None = None
    ambito: Literal["estado", "autonomico", "local", "ue", "internacional"] | None = None
    boe_ref: str


class Competencia(Base):
    ambito: Literal["estado", "autonomico", "local", "ue", "internacional"]
    organo: str
    materia: str | None = None
    fundamento: str
    estado: Literal["declarada", "pendiente", "revisada", "validada", "descartada"] = "declarada"


class Reserva(Base):
    tipo: Literal["ley", "ley_organica"]
    materia: str
    precepto: str
    estado: Literal["declarada", "pendiente", "revisada", "validada", "descartada"] = "declarada"


class HabilitacionRegistro(Base):
    norma_habilitante: str
    norma_habilitada: str | None = None
    materia: str
    limites: str | None = None
    estado: Literal["declarada", "pendiente", "revisada", "validada", "descartada"] = "declarada"


class Publicacion(Base):
    fecha: date
    boletin: str
    referencia: str | None = None


class FuenteOficial(Base):
    url: str
    fecha_consulta: date


class Norma(Base):
    """Ficha del Módulo R."""

    id: str
    denominacion: str
    numero: str | None = None
    fecha: date | None = None
    tipo_disposicion: str
    naturaleza_juridica: str
    rango: Rango
    fundamento: str | None = None
    ambito_territorial: Literal["estado", "autonomico", "local", "ue", "internacional"]
    ambito_material: str | None = None
    organo_emisor: str
    competencia: Competencia
    reservas: list[Reserva] = Field(default_factory=list)
    habilitaciones: list[HabilitacionRegistro] = Field(default_factory=list)
    publicacion: Publicacion
    entrada_vigor: date
    modificacion: date | None = None
    derogacion: date | None = None
    vigencia: Literal[
        "vigente", "derogada", "parcialmente_derogada", "suspendida", "no_vigente"
    ] = "vigente"
    desarrolla: list[str] = Field(default_factory=list)
    modifica: list[str] = Field(default_factory=list)
    deroga: list[str] = Field(default_factory=list)
    relacionadas: list[str] = Field(default_factory=list)
    fuente_oficial: FuenteOficial
    articulos_justificacion: list[str]
    estado_revision: EstadoRevision
    trazabilidad: Trazabilidad


class Relacion(Base):
    tipo: TipoRelacion
    destino: str
    nota: str
    fundamento: str | None = None
    materia: str | None = None
    fase: str | None = None
    version: str | None = None
    estado: Literal["declarada", "pendiente", "revisada", "validada", "descartada"] = "declarada"


class Supuesto(Base):
    descripcion: str
    formula: Formula


class Consecuencia(Base):
    descripcion: str
    accion: str | None = None
    formula: Formula | None = None

    @model_validator(mode="after")
    def _accion_o_formula(self) -> Consecuencia:
        if self.accion is None and self.formula is None:
            raise ValueError("La consecuencia necesita 'accion' o 'formula'")
        return self


class Excepcion(Base):
    id: str
    descripcion: str
    formula: Formula
    fuente: str


class Habilitacion(Base):
    norma: str
    materia: str
    referencia: str


class Hipotesis(Base):
    id: str
    descripcion: str
    estado: Literal["propuesta", "revisada", "validada", "descartada"]


class SancionDisposicion(Base):
    tipo: Literal["multa", "privacion", "suspension", "retirada", "otra"]
    cuantia: float | None = None
    moneda: str | None = None
    graduacion: str | None = None
    precepto: str


class Disposicion(Base):
    id: str
    naturaleza: Literal["norma"] = "norma"
    norma: NormaRef
    unidad: Literal["articulo", "apartado", "letra", "da", "dt", "dd", "df", "anexo"]
    texto_original: str
    version: Version
    sujeto: list[dict[str, str]]
    supuesto: Supuesto
    condiciones: list[Supuesto] = Field(default_factory=list)
    consecuencia: Consecuencia
    modalidad: Modalidad
    excepciones: list[Excepcion] = Field(default_factory=list)
    relaciones: list[Relacion] = Field(default_factory=list)
    habilitacion: Habilitacion | None = None
    calificacion: Calificacion | None = None
    sancion: SancionDisposicion | None = None
    perdida_puntos: int | None = None
    hipotesis: list[Hipotesis] = Field(default_factory=list)
    estado_revision: EstadoRevision
    trazabilidad: Trazabilidad

    def guard(self, hechos: set[str], constantes: dict[str, str]) -> bool:
        """Guarda de aplicación: supuesto y condiciones, menos excepciones."""
        if not self.supuesto.formula.evaluar(hechos, constantes):
            return False
        if any(not c.formula.evaluar(hechos, constantes) for c in self.condiciones):
            return False
        return not any(e.formula.evaluar(hechos, constantes) for e in self.excepciones)

    def vigente_en(self, fecha: date) -> bool:
        inicio = self.version.valid_from
        fin = self.version.valid_to
        return inicio <= fecha and (fin is None or fecha < fin)


class Conducta(Base):
    descripcion: str
    formula: Formula


class ResultadoCorrespondencia(Base):
    estado: Literal["conforme", "discrepancia", "no_aplicable", "pendiente"]
    evidencia: str


class SancionInfraccion(Base):
    tipo: Literal["multa", "privacion", "suspension", "retirada", "otra"]
    cuantia: float | None = None
    moneda: str | None = None
    graduacion: str | None = None
    precepto: str


class Correspondencia(Base):
    G1: ResultadoCorrespondencia
    G2: ResultadoCorrespondencia
    G3: ResultadoCorrespondencia
    G4: ResultadoCorrespondencia
    G5: ResultadoCorrespondencia
    G6: ResultadoCorrespondencia
    G7: ResultadoCorrespondencia
    G8: ResultadoCorrespondencia
    G9: ResultadoCorrespondencia
    G10: ResultadoCorrespondencia


class Infraccion(Base):
    id: str
    naturaleza: Literal["codificacion_administrativa"] = "codificacion_administrativa"
    codigo_arci: str
    version_arci: str
    fecha_actualizacion: date
    conducta: Conducta
    precepto_legal: str
    precepto_reglamentario: str | None = None
    calificacion: Calificacion
    sancion: SancionInfraccion
    perdida_puntos: int | None = None
    fundamento_puntos: str | None = None
    correspondencia: Correspondencia | None = None
    estado: Literal["valida", "discrepancia", "sin_precepto", "revisar"] = "revisar"
    trazabilidad: Trazabilidad


class Escenario(Base):
    id: str
    descripcion: str
    hechos: list[str] = Field(default_factory=list)
    constantes: dict[str, str] = Field(default_factory=dict)
    origen: Literal["curado", "twise", "limite", "sancionador", "procedimiento"] = "curado"

    @field_validator("hechos")
    @classmethod
    def _hechos_validos(_cls, valores: list[str]) -> list[str]:
        for valor in valores:
            if not valor.endswith(")") or "(" not in valor:
                raise ValueError(f"Hecho no ground: {valor}")
        return valores

    def conjunto_hechos(self) -> set[str]:
        return set(self.hechos)


class FaseProcedimiento(Base):
    id: str
    nombre: str
    norma_aplicable: str
    norma_supletoria: str | None = None
    organo_competente: str
    plazo_dias: int | None = None
    requisitos: list[str] = Field(default_factory=list)
    garantias: list[str] = Field(default_factory=list)


class Procedimiento(Base):
    id: str
    nombre: str
    fases: list[FaseProcedimiento]
    fecha_hechos: date | None = None
    observaciones: str | None = None


class RequisitoConductor(Base):
    id: str
    descripcion: str
    norma_legal: str
    norma_reglamentaria: str | None = None
    obligatorio: bool = True


class Autorizacion(Base):
    id: str
    titular: str
    clase: str
    estado: Literal[
        "solicitada",
        "expedida",
        "vigente",
        "prorrogada",
        "suspendida",
        "perdida_vigencia",
        "nula",
    ]
    requisitos: list[str] = Field(default_factory=list)
    restricciones: list[str] = Field(default_factory=list)
    puntos: int | None = None
    fecha_estado: date | None = None


class DatosConductores(Base):
    id: str
    requisitos: list[RequisitoConductor] = Field(default_factory=list)
    autorizaciones: list[Autorizacion] = Field(default_factory=list)


class Universo(Base):
    id: str
    descripcion: str
    escenarios: list[Escenario]


class Corpus(Base):
    """Contenedor agregado de un corpus cargado."""

    nombre: str
    normas: list[Norma] = Field(default_factory=list)
    disposiciones: list[Disposicion] = Field(default_factory=list)
    infracciones: list[Infraccion] = Field(default_factory=list)
    universo: Universo | None = None
    procedimiento: Procedimiento | None = None
    conductores: DatosConductores | None = None
