"""API pública del paquete formal, cargada de forma diferida.

La importación del módulo de inferencia de subsunciones y de las herramientas de
validación del vocabulario no debe exigir Z3. Los componentes que sí construyen
solvers se importan únicamente cuando se solicita explícitamente su símbolo.
"""

from __future__ import annotations

from typing import Any

from auditoria.formal.base import BaseFormal, Perfil, ReglaFormal, accion_de
from auditoria.formal.vocabulario import Vocabulario

__all__ = [
    "BaseFormal",
    "Perfil",
    "ReglaFormal",
    "Vocabulario",
    "accion_de",
]


def __getattr__(nombre: str) -> Any:
    """Carga solo el submódulo que proporciona el símbolo solicitado."""
    if nombre == "vocabulario_desde_corpus":
        from auditoria.formal.base import vocabulario_desde_corpus

        return vocabulario_desde_corpus
    if nombre in ("BaseFormal", "Perfil", "ReglaFormal", "accion_de"):
        from auditoria.formal import base

        return getattr(base, nombre)
    if nombre == "Vocabulario":
        from auditoria.formal import vocabulario

        return getattr(vocabulario, nombre)
    raise AttributeError(f"module {__name__!r} has no attribute {nombre!r}")
