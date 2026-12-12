"""Errores explícitos del dominio."""

from __future__ import annotations


class AuditoriaError(Exception):
    """Error base del sistema."""


class ErrorDeEsquema(AuditoriaError):
    """Un artefacto no cumple su esquema."""


class ErrorDeCarga(AuditoriaError):
    """No se pudo cargar un corpus o un artefacto."""


class ErrorDeVocabulario(AuditoriaError):
    """Se usó un predicado, sort o constante no declarados."""


class ErrorDeFormalizacion(AuditoriaError):
    """Una disposición no puede traducirse a la base formal."""


class ErrorDeFecha(AuditoriaError):
    """Una fecha es inválida o no permite resolver una versión."""
