"""AST de fórmulas: predicados, conjunción, disyunción y negación.

El AST es deliberadamente pequeño. Cualquier operador nuevo exige ampliar el
vocabulario y la traducción formal (ver docs/03-modelo-formal.md).
"""

from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

from auditoria.errores import ErrorDeFormalizacion


class Comparacion(BaseModel):
    """Comparación numérica ``fn(args) op valor`` o ``fn(args) op contra(args2) + mas``.

    Las funciones numéricas están declaradas en el vocabulario con su unidad.
    Un hecho numérico ground se escribe ``fn(arg1,...,valor)``; por ejemplo
    ``velocidad(vehiculo1,130)``.
    """

    model_config = ConfigDict(extra="forbid")

    fn: str
    args: list[Any] = Field(default_factory=list)
    op: Literal["<", "<=", ">", ">=", "==", "!="]
    valor: float | None = None
    contra: dict[str, Any] | None = None  # {"fn": str, "args": [..]}
    mas: float = 0.0

    @model_validator(mode="after")
    def _valor_o_contra(self) -> Comparacion:
        if (self.valor is None) == (self.contra is None):
            raise ValueError("cmp necesita exactamente uno de 'valor' o 'contra'")
        return self


_OPS = {
    "<": lambda a, b: a < b,
    "<=": lambda a, b: a <= b,
    ">": lambda a, b: a > b,
    ">=": lambda a, b: a >= b,
    "==": lambda a, b: a == b,
    "!=": lambda a, b: a != b,
}


def _sustituir(args: list[Any], constantes: dict[str, str]) -> list[str]:
    return [constantes[a] if isinstance(a, str) and a in constantes else str(a) for a in args]


def valor_numerico(
    fn: str, args: list[Any], hechos: set[str], constantes: dict[str, str]
) -> float | None:
    """Valor de ``fn(args)`` según los hechos ground, o ``None`` si no consta."""
    prefijo = f"{fn}({','.join(_sustituir(args, constantes))}" + ("," if args else "")
    for hecho in hechos:
        if hecho.startswith(prefijo) and hecho.endswith(")"):
            try:
                return float(hecho[len(prefijo) : -1])
            except ValueError:
                continue
    return None


class Formula(BaseModel):
    """Fórmula del vocabulario, en formato AST."""

    model_config = ConfigDict(extra="forbid", populate_by_name=True)

    pred: str | None = None
    args: list[Any] = Field(default_factory=list)
    and_: list[Formula] | None = Field(default=None, alias="and")
    or_: list[Formula] | None = Field(default=None, alias="or")
    not_: Formula | None = Field(default=None, alias="not")
    cmp: Comparacion | None = None

    @model_validator(mode="after")
    def _exactamente_un_operador(self) -> Formula:
        operadores = [
            self.pred is not None,
            self.and_ is not None,
            self.or_ is not None,
            self.not_ is not None,
            self.cmp is not None,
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
        if self.cmp is not None:
            c = self.cmp
            izq = valor_numerico(c.fn, c.args, hechos, constantes)
            if c.contra is not None:
                der = valor_numerico(c.contra["fn"], c.contra.get("args", []), hechos, constantes)
                if der is not None:
                    der += c.mas
            else:
                der = c.valor
            if izq is None or der is None:
                return False  # dato ausente: la comparación no se da por cumplida
            return bool(_OPS[c.op](izq, der))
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
        if self.cmp is not None:
            return {(f"fn:{self.cmp.fn}", len(self.cmp.args))}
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
        if self.cmp is not None:
            return {"cmp": self.cmp.model_dump(exclude_none=True)}
        raise ErrorDeFormalizacion("Fórmula sin operador")


Formula.model_rebuild()
