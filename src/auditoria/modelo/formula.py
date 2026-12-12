"""AST de fórmulas: predicados, conjunción, disyunción y negación.

El AST es deliberadamente pequeño. Cualquier operador nuevo exige ampliar el
vocabulario y la traducción formal (ver docs/03-modelo-formal.md).
"""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, ConfigDict, Field, model_validator

from auditoria.errores import ErrorDeFormalizacion


class Formula(BaseModel):
    """Fórmula del vocabulario, en formato AST."""

    model_config = ConfigDict(extra="forbid", populate_by_name=True)

    pred: str | None = None
    args: list[Any] = Field(default_factory=list)
    and_: list[Formula] | None = Field(default=None, alias="and")
    or_: list[Formula] | None = Field(default=None, alias="or")
    not_: Formula | None = Field(default=None, alias="not")

    @model_validator(mode="after")
    def _exactamente_un_operador(self) -> Formula:
        operadores = [
            self.pred is not None,
            self.and_ is not None,
            self.or_ is not None,
            self.not_ is not None,
        ]
        if sum(operadores) != 1:
            raise ValueError("La fórmula debe tener exactamente un operador")
        if self.and_ is not None and not self.and_:
            raise ValueError("'and' no puede estar vacío")
        if self.or_ is not None and not self.or_:
            raise ValueError("'or' no puede estar vacío")
        if self.not_ is None and self.pred is not None and not isinstance(self.args, list):
            raise ValueError("'args' debe ser una lista")
        return self

    def evaluar(self, hechos: set[str], constantes: dict[str, str] | None = None) -> bool:
        """Evalúa la fórmula contra un conjunto de hechos ground.

        Los hechos se representan como ``pred(arg1,arg2)``. Las variables se
        sustituyen por las constantes del escenario.
        """
        constantes = constantes or {}
        if self.pred is not None:
            return self._atomo(constantes) in hechos
        if self.and_ is not None:
            return all(f.evaluar(hechos, constantes) for f in self.and_)
        if self.or_ is not None:
            return any(f.evaluar(hechos, constantes) for f in self.or_)
        if self.not_ is not None:
            return not self.not_.evaluar(hechos, constantes)
        raise ErrorDeFormalizacion("Fórmula sin operador")

    def _atomo(self, constantes: dict[str, str]) -> str:
        if self.pred is None:
            raise ErrorDeFormalizacion("Se esperaba un predicado")
        valores = []
        for arg in self.args:
            if isinstance(arg, str) and arg in constantes:
                valores.append(constantes[arg])
            else:
                valores.append(str(arg))
        return f"{self.pred}({','.join(valores)})"

    def firmas(self) -> set[tuple[str, int]]:
        """Predicados y aridades usados por la fórmula."""
        if self.pred is not None:
            return {(self.pred, len(self.args))}
        firmas: set[tuple[str, int]] = set()
        for sub in self._subformulas():
            firmas |= sub.firmas()
        return firmas

    def _subformulas(self) -> list[Formula]:
        if self.and_ is not None:
            return list(self.and_)
        if self.or_ is not None:
            return list(self.or_)
        if self.not_ is not None:
            return [self.not_]
        return []

    def variables(self) -> set[str]:
        """Nombres de argumentos que parecen variables (no constantes)."""
        variables: set[str] = set()
        if self.pred is not None:
            for arg in self.args:
                if isinstance(arg, str):
                    variables.add(arg)
        for sub in self._subformulas():
            variables |= sub.variables()
        return variables

    def a_dict(self) -> dict[str, Any]:
        if self.pred is not None:
            return {"pred": self.pred, "args": list(self.args)}
        if self.and_ is not None:
            return {"and": [f.a_dict() for f in self.and_]}
        if self.or_ is not None:
            return {"or": [f.a_dict() for f in self.or_]}
        if self.not_ is not None:
            return {"not": self.not_.a_dict()}
        raise ErrorDeFormalizacion("Fórmula sin operador")


Formula.model_rebuild()
