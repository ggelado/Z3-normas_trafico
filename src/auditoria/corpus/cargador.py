"""Carga de un corpus desde YAML y validación contra los esquemas."""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any, TypeVar, cast

import jsonschema
import yaml
from pydantic import BaseModel, ValidationError

from auditoria.errores import ErrorDeCarga, ErrorDeEsquema
from auditoria.modelo.entidades import (
    Corpus,
    DatosConductores,
    Disposicion,
    Infraccion,
    Norma,
    Procedimiento,
    Universo,
)

M = TypeVar("M", bound=BaseModel)

NOMBRES = {
    "normas": "norma",
    "disposiciones": "disposicion",
    "infracciones": "infraccion",
}


def _raiz_repositorio() -> Path:
    return Path(__file__).resolve().parents[3]


def _directorio_esquemas() -> Path:
    entorno = os.environ.get("AUDITORIA_ESQUEMAS")
    if entorno:
        return Path(entorno)
    candidato = _raiz_repositorio() / "docs" / "esquema"
    if candidato.is_dir():
        return candidato
    return Path(__file__).resolve().parent / "esquema"


def cargar_documentos(ruta: Path) -> list[dict[str, Any]]:
    """Carga todos los documentos YAML de un fichero o directorio."""
    if not ruta.exists():
        return []
    ficheros: list[Path]
    if ruta.is_dir():
        ficheros = sorted(ruta.glob("*.yaml")) + sorted(ruta.glob("*.yml"))
    else:
        ficheros = [ruta]
    documentos: list[dict[str, Any]] = []
    for fichero in ficheros:
        try:
            with fichero.open(encoding="utf-8") as fh:
                for documento in yaml.safe_load_all(fh):
                    if documento is None:
                        continue
                    if not isinstance(documento, dict):
                        raise ErrorDeCarga(f"{fichero}: se esperaba un objeto YAML")
                    documentos.append(documento)
        except yaml.YAMLError as exc:
            raise ErrorDeCarga(f"{fichero}: YAML inválido: {exc}") from exc
    return documentos


def _esquema(nombre: str) -> dict[str, Any] | None:
    ruta = _directorio_esquemas() / f"{nombre}.schema.json"
    if not ruta.exists():
        return None
    try:
        with ruta.open(encoding="utf-8") as fh:
            return cast(dict[str, Any], json.load(fh))
    except json.JSONDecodeError as exc:
        raise ErrorDeEsquema(f"Esquema inválido {ruta}: {exc}") from exc


def _validar(datos: dict[str, Any], tipo: str) -> None:
    esquema = _esquema(tipo)
    if esquema is None:
        return
    try:
        jsonschema.validate(datos, esquema)
    except jsonschema.ValidationError as exc:
        ruta = "/".join(str(p) for p in exc.absolute_path)
        raise ErrorDeEsquema(f"{tipo}: {ruta or '(raíz)'}: {exc.message}") from exc


def _parsear(datos: dict[str, Any], modelo: type[M], tipo: str) -> M:
    try:
        return modelo.model_validate(datos)
    except ValidationError as exc:
        raise ErrorDeEsquema(f"{tipo}: {exc}") from exc


class CargadorCorpus:
    """Carga un corpus estructurado.

    Estructura admitida::

        corpus/<nombre>/
            normas.yaml | normas/*.yaml
            disposiciones.yaml | disposiciones/*.yaml
            infracciones.yaml | infracciones/*.yaml
            escenarios.yaml | escenarios/*.yaml
            procedimiento.yaml
            conductores.yaml
    """

    def __init__(self, ruta: Path | str, validar: bool = True) -> None:
        self.ruta = Path(ruta)
        self.validar = validar

    def _documentos(self, nombre: str) -> list[dict[str, Any]]:
        return cargar_documentos(self.ruta / f"{nombre}.yaml") + cargar_documentos(
            self.ruta / nombre
        )

    def cargar(self) -> Corpus:
        if not self.ruta.is_dir():
            raise ErrorDeCarga(f"No existe el directorio de corpus: {self.ruta}")

        normas: list[Norma] = []
        for datos in self._documentos("normas"):
            if self.validar:
                _validar(datos, "norma")
            normas.append(_parsear(datos, Norma, "norma"))

        disposiciones: list[Disposicion] = []
        for datos in self._documentos("disposiciones"):
            if self.validar:
                _validar(datos, "disposicion")
            disposiciones.append(_parsear(datos, Disposicion, "disposicion"))

        infracciones: list[Infraccion] = []
        for datos in self._documentos("infracciones"):
            if self.validar:
                _validar(datos, "infraccion")
            infracciones.append(_parsear(datos, Infraccion, "infraccion"))

        universos: list[Universo] = []
        for datos in self._documentos("escenarios"):
            universos.append(_parsear(datos, Universo, "universo"))

        if len(universos) > 1:
            raise ErrorDeCarga("El corpus solo puede declarar un universo de escenarios")
        universo = universos[0] if universos else None

        procedimiento: Procedimiento | None = None
        docs_procedimiento = self._documentos("procedimiento")
        if len(docs_procedimiento) > 1:
            raise ErrorDeCarga("El corpus solo puede declarar un procedimiento")
        if docs_procedimiento:
            procedimiento = _parsear(docs_procedimiento[0], Procedimiento, "procedimiento")

        conductores: DatosConductores | None = None
        docs_conductores = self._documentos("conductores")
        if len(docs_conductores) > 1:
            raise ErrorDeCarga("El corpus solo puede declarar un bloque de conductores")
        if docs_conductores:
            conductores = _parsear(docs_conductores[0], DatosConductores, "conductores")

        _comprobar_unicos(normas, disposiciones, infracciones)
        return Corpus(
            nombre=self.ruta.name,
            normas=normas,
            disposiciones=disposiciones,
            infracciones=infracciones,
            universo=universo,
            procedimiento=procedimiento,
            conductores=conductores,
        )


def _comprobar_unicos(
    normas: list[Norma], disposiciones: list[Disposicion], infracciones: list[Infraccion]
) -> None:
    def unicos(items: list[Any], etiqueta: str) -> None:
        vistos: set[str] = set()
        for item in items:
            if item.id in vistos:
                raise ErrorDeCarga(f"{etiqueta} duplicada: {item.id}")
            vistos.add(item.id)

    unicos(normas, "Norma")
    unicos(disposiciones, "Disposición")
    unicos(infracciones, "Infracción")


def cargar_corpus(ruta: Path | str, validar: bool = True) -> Corpus:
    return CargadorCorpus(ruta, validar=validar).cargar()
