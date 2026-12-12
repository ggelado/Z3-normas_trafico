"""Vocabulario controlado: predicados, acciones y constantes."""

from __future__ import annotations

from dataclasses import dataclass, field

from auditoria.errores import ErrorDeVocabulario
from auditoria.modelo.entidades import Corpus, Disposicion
from auditoria.modelo.formula import Formula


@dataclass
class Vocabulario:
    """Vocabulario efectivo de un corpus.

    En el piloto se infiere de las disposiciones y los escenarios. Un
    vocabulario declarado puede restringirlo y versionarlo.
    """

    predicados: set[tuple[str, int]] = field(default_factory=set)
    acciones: set[str] = field(default_factory=set)
    constantes: set[str] = field(default_factory=set)
    version: str = "0.1"

    def declarar_predicado(self, nombre: str, aridad: int) -> None:
        self.predicados.add((nombre, aridad))

    def declarar_accion(self, accion: str) -> None:
        self.acciones.add(accion)

    def validar_formula(self, formula: Formula, contexto: str) -> None:
        for nombre, aridad in formula.firmas():
            if (nombre, aridad) not in self.predicados:
                raise ErrorDeVocabulario(
                    f"{contexto}: predicado no declarado {nombre}/{aridad}"
                )

    def validar_disposicion(self, disposicion: Disposicion) -> None:
        self.validar_formula(disposicion.supuesto.formula, disposicion.id)
        for condicion in disposicion.condiciones:
            self.validar_formula(condicion.formula, disposicion.id)
        for excepcion in disposicion.excepciones:
            self.validar_formula(excepcion.formula, disposicion.id)
        if disposicion.consecuencia.formula is not None:
            self.validar_formula(disposicion.consecuencia.formula, disposicion.id)
        if disposicion.consecuencia.accion is not None:
            if (
                self.acciones
                and disposicion.consecuencia.accion not in self.acciones
                and disposicion.modalidad != "ninguna"
            ):
                raise ErrorDeVocabulario(
                    f"{disposicion.id}: acción no declarada {disposicion.consecuencia.accion}"
                )


def vocabulario_desde_corpus(corpus: Corpus) -> Vocabulario:
    vocabulario = Vocabulario()
    for disposicion in corpus.disposiciones:
        for formula in _formulas(disposicion):
            for nombre, aridad in formula.firmas():
                vocabulario.declarar_predicado(nombre, aridad)
        if disposicion.consecuencia.accion:
            vocabulario.declarar_accion(disposicion.consecuencia.accion)
    for infraccion in corpus.infracciones:
        for nombre, aridad in infraccion.conducta.formula.firmas():
            vocabulario.declarar_predicado(nombre, aridad)
    if corpus.universo:
        for escenario in corpus.universo.escenarios:
            for hecho in escenario.hechos:
                nombre, resto = hecho.split("(", 1)
                args = resto[:-1]
                aridad = 0 if not args else len(args.split(","))
                vocabulario.declarar_predicado(nombre, aridad)
            vocabulario.constantes.update(escenario.constantes.values())
    return vocabulario


def _formulas(disposicion: Disposicion) -> list[Formula]:
    formulas = [disposicion.supuesto.formula]
    formulas.extend(c.formula for c in disposicion.condiciones)
    formulas.extend(e.formula for e in disposicion.excepciones)
    if disposicion.consecuencia.formula is not None:
        formulas.append(disposicion.consecuencia.formula)
    return formulas
