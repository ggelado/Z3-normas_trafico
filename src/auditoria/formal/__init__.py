"""API pública del paquete formal, cargada de forma diferida.

La importación del módulo de inferencia de subsunciones y de las herramientas de
validación del vocabulario no debe exigir Z3. Los componentes que sí construyen
solvers se importan únicamente cuando se solicita explícitamente su símbolo.
"""

from __future__ import annotations

from typing import Any

__all__ = [
    "BaseFormal",
    "Perfil",
    "ReglaFormal",
    "Vocabulario",
    "accion_de",
    "vocabulario_desde_corpus",
]

_BASE = {"BaseFormal", "Perfil", "ReglaFormal", "accion_de"}
_VOCABULARIO = {"Vocabulario", "vocabulario_desde_corpus"}


def __getattr__(nombre: str) -> Any:
    """Carga solo el submódulo que proporciona el símbolo solicitado."""
    if nombre in _BASE:
        from auditoria.formal import base

        return getattr(base, nombre)
    if nombre in _VOCABULARIO:
        from auditoria.formal import vocabulario

        return getattr(vocabulario, nombre)
    raise AttributeError(f"module {__name__!r} has no attribute {nombre!r}")
