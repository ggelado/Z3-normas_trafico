"""Base formal: reglas, escenarios y traducción a Z3 (modo escenarios).

El piloto usa un universo finito de escenarios ``Q``. Cada escenario se evalúa
de forma ground: los predicados de las fórmulas se comprueban contra los hechos
declarados. Z3 se emplea para consistencia, cores y comprobaciones simbólicas de
satisfacibilidad de guardas, sin cuantificadores.
"""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass
from datetime import date
from pathlib import Path

import z3

from auditoria.errores import ErrorDeFormalizacion
from auditoria.formal.inferencia import Subsuncion, cargar_subsunciones, cerrar_hechos
from auditoria.formal.vocabulario import Vocabulario, vocabulario_desde_corpus
from auditoria.modelo.entidades import Corpus, Disposicion, Escenario
from auditoria.modelo.formula import Formula

# Modalidades que se consideran contrarias para la misma acción.
CONTRARIAS: tuple[tuple[str, str], ...] = (
    ("prohibicion", "obligacion"),
    ("prohibicion", "permiso"),
    ("prohibicion", "derecho"),
    ("prohibicion", "facultad"),
    ("exencion", "obligacion"),
    ("exencion", "prohibicion"),
)

RELACIONES_PREVALENCIA = {
    "especialidad",
    "desplazamiento",
    "aplicacion_temporal",
    "supletoriedad",
}

ORDEN_RANGO = [
    "constitucional",
    "ue_originario",
    "ley",
    "ley_autonomica",
    "internacional",
    "ue_derivado",
    "reglamento",
    "reglamento_autonomico",
    "local",
]


@dataclass(frozen=True)
class Accion:
    modalidad: str
    accion: str

    def clave(self) -> str:
        return f"{self.modalidad}:{self.accion}"


@dataclass(frozen=True)
class ReglaFormal:
    disposicion: Disposicion
    acciones: tuple[Accion, ...]
    subsunciones: tuple[Subsuncion, ...] = ()

    @property
    def id(self) -> str:
        return self.disposicion.id

    def aplicable(self, escenario: Escenario) -> bool:
        hechos = escenario.conjunto_hechos()
        if self.subsunciones:
            hechos = cerrar_hechos(hechos, self.subsunciones)
        return self.disposicion.guard(hechos, escenario.constantes)


@dataclass(frozen=True)
class Perfil:
    """Consecuencias observadas: (escenario, modalidad, acción)."""

    consecuencias: frozenset[tuple[str, str, str]]

    def __sub__(self, otro: Perfil) -> set[tuple[str, str, str]]:
        return set(self.consecuencias) - set(otro.consecuencias)

    def __or__(self, otro: Perfil) -> Perfil:
        return Perfil(self.consecuencias | otro.consecuencias)

    def diferencia_simetrica(self, otro: Perfil) -> set[tuple[str, str, str]]:
        return set(self.consecuencias) ^ set(otro.consecuencias)

    def __len__(self) -> int:
        return len(self.consecuencias)


def accion_de(disposicion: Disposicion) -> Accion | None:
    if disposicion.modalidad == "ninguna":
        return None
    consecuencia = disposicion.consecuencia
    if consecuencia.accion:
        return Accion(disposicion.modalidad, consecuencia.accion)
    if consecuencia.formula is not None:
        formula = consecuencia.formula
        if formula.pred is not None:
            return Accion(disposicion.modalidad, formula.pred)
        if formula.cmp is not None:
            return Accion(disposicion.modalidad, f"cmp:{formula.cmp.fn}")
        return Accion(disposicion.modalidad, "formula:compuesta")
    return None


def clave_deontica(escenario: str, accion: Accion) -> str:
    limpio = accion.accion.replace(" ", "_").replace(":", "_")
    return f"deontico_{escenario}_{accion.modalidad}_{limpio}"


def formula_a_z3(formula: Formula, atomos: dict[str, z3.BoolRef]) -> z3.BoolRef:
    """Traduce una fórmula proposicional a Z3 reutilizando átomos."""
    if formula.pred is not None:
        clave = f"{formula.pred}({','.join(str(a) for a in formula.args)})"
        if clave not in atomos:
            atomos[clave] = z3.Bool(f"atom_{len(atomos)}_{formula.pred}")
        return atomos[clave]
    if formula.and_ is not None:
        return z3.And([formula_a_z3(f, atomos) for f in formula.and_])
    if formula.or_ is not None:
        return z3.Or([formula_a_z3(f, atomos) for f in formula.or_])
    if formula.not_ is not None:
        return z3.Not(formula_a_z3(formula.not_, atomos))
    if formula.cmp is not None:
        c = formula.cmp

        def _num(fn: str, args: list[object]) -> z3.ArithRef:
            return z3.Real(f"num_{fn}({','.join(str(a) for a in args)})")

        izq = _num(c.fn, c.args)
        der = (
            _num(c.contra["fn"], c.contra.get("args", [])) + c.mas
            if c.contra is not None
            else z3.RealVal(c.valor)
        )
        ops = {
            "<": izq < der,
            "<=": izq <= der,
            ">": izq > der,
            ">=": izq >= der,
            "==": izq == der,
            "!=": izq != der,
        }
        return ops[c.op]
    raise ErrorDeFormalizacion("Fórmula sin operador")


def formula_satisfacible(formula: Formula) -> bool:
    atomos: dict[str, z3.BoolRef] = {}
    solver = z3.Solver()
    solver.add(formula_a_z3(formula, atomos))
    return bool(solver.check() == z3.sat)


def _tautologia() -> Formula:
    atomo = {"pred": "tautologia", "args": []}
    return Formula.model_validate({"or": [atomo, {"not": atomo}]})


def _conjuncion(formulas: list[Formula]) -> Formula:
    if not formulas:
        return _tautologia()
    if len(formulas) == 1:
        return formulas[0]
    return Formula.model_validate({"and": [f.a_dict() for f in formulas]})


class BaseFormal:
    """Compilación del corpus al modo escenarios."""

    def __init__(
        self,
        corpus: Corpus,
        fecha_corte: date,
        fecha_hechos: date | None = None,
        vocabulario: Vocabulario | None = None,
        subsunciones: list[Subsuncion] | None = None,
    ) -> None:
        if corpus.universo is None:
            raise ErrorDeFormalizacion("El corpus no declara universo de escenarios")
        self.corpus = corpus
        self.fecha_corte = fecha_corte
        self.fecha_hechos = fecha_hechos or fecha_corte
        self.vocabulario = vocabulario or vocabulario_desde_corpus(corpus)
        self.subsunciones = (
            subsunciones if subsunciones is not None else _subsunciones_por_defecto()
        )
        self.escenarios: list[Escenario] = corpus.universo.escenarios
        self._validar_vocabulario()
        self.reglas: list[ReglaFormal] = self._construir_reglas()
        self._cache_perfil: dict[tuple[date, frozenset[str]], Perfil] = {}
        self._cache_solver: dict[
            tuple[str, date, frozenset[str]], tuple[z3.Solver, dict[str, str]]
        ] = {}

    def _validar_vocabulario(self) -> None:
        for disposicion in self.corpus.disposiciones:
            self.vocabulario.validar_disposicion(disposicion)

    def _construir_reglas(self) -> list[ReglaFormal]:
        reglas: list[ReglaFormal] = []
        subsunciones = tuple(self.subsunciones)
        for disposicion in self.corpus.disposiciones:
            accion = accion_de(disposicion)
            acciones = (accion,) if accion is not None else ()
            reglas.append(ReglaFormal(disposicion, acciones, subsunciones))
        return reglas

    # ------------------------------------------------------------------
    # Consultas de vigencia y aplicabilidad
    # ------------------------------------------------------------------
    def reglas_vigentes(self, fecha: date) -> list[ReglaFormal]:
        return [r for r in self.reglas if r.disposicion.vigente_en(fecha)]

    def vigentes_por_id(self, fecha: date) -> dict[str, ReglaFormal]:
        return {r.id: r for r in self.reglas_vigentes(fecha)}

    def aplicables(self, escenario: Escenario, fecha: date | None = None) -> list[ReglaFormal]:
        fecha = fecha or self.fecha_corte
        return [r for r in self.reglas_vigentes(fecha) if r.aplicable(escenario)]

    def reglas_por_id(self) -> dict[str, ReglaFormal]:
        return {r.id: r for r in self.reglas}

    def escenario_por_id(self, identificador: str) -> Escenario | None:
        for escenario in self.escenarios:
            if escenario.id == identificador:
                return escenario
        return None

    # ------------------------------------------------------------------
    # Perfiles
    # ------------------------------------------------------------------
    def perfil(self, fecha: date | None = None, omitir: Iterable[str] = ()) -> Perfil:
        fecha = fecha or self.fecha_corte
        omitir_set = frozenset(omitir)
        clave = (fecha, omitir_set)
        if clave in self._cache_perfil:
            return self._cache_perfil[clave]
        consecuencias: set[tuple[str, str, str]] = set()
        for escenario in self.escenarios:
            for regla in self.aplicables(escenario, fecha):
                if regla.id in omitir_set:
                    continue
                for accion in regla.acciones:
                    consecuencias.add((escenario.id, accion.modalidad, accion.accion))
        perfil = Perfil(frozenset(consecuencias))
        self._cache_perfil[clave] = perfil
        return perfil

    def perfil_regla(
        self, regla: ReglaFormal, fecha: date | None = None
    ) -> Perfil:
        fecha = fecha or self.fecha_corte
        consecuencias = {
            (escenario.id, accion.modalidad, accion.accion)
            for escenario in self.escenarios
            if regla.disposicion.vigente_en(fecha) and regla.aplicable(escenario)
            for accion in regla.acciones
        }
        return Perfil(frozenset(consecuencias))

    # ------------------------------------------------------------------
    # Z3: consistencia de un escenario
    # ------------------------------------------------------------------
    def solver(
        self,
        escenario: Escenario,
        fecha: date | None = None,
        omitir: Iterable[str] = (),
        contrarias: bool = True,
    ) -> tuple[z3.Solver, dict[str, str]]:
        fecha = fecha or self.fecha_corte
        omitir_set = frozenset(omitir)
        clave_cache = (escenario.id, fecha, omitir_set)
        if contrarias and clave_cache in self._cache_solver:
            return self._cache_solver[clave_cache]

        solver = z3.Solver()
        nombres: dict[str, str] = {}
        reglas = [
            r for r in self.aplicables(escenario, fecha) if r.id not in omitir_set
        ]

        for regla in reglas:
            for accion in regla.acciones:
                nombre = clave_deontica(escenario.id, accion)
                literal = z3.Bool(nombre)
                etiqueta = f"regla:{regla.id}"
                if etiqueta in nombres and nombres[etiqueta] != regla.id:
                    raise ErrorDeFormalizacion(f"Etiqueta Z3 duplicada: {etiqueta}")
                solver.assert_and_track(literal, etiqueta)
                nombres[etiqueta] = regla.id

        if contrarias and reglas:
            acciones: list[str] = sorted({a.accion for r in reglas for a in r.acciones})
            for nombre_accion in acciones:
                for mod_a, mod_b in CONTRARIAS:
                    a = z3.Bool(clave_deontica(escenario.id, Accion(mod_a, nombre_accion)))
                    b = z3.Bool(clave_deontica(escenario.id, Accion(mod_b, nombre_accion)))
                    etiqueta = f"axioma:{mod_a}-{mod_b}:{nombre_accion}"
                    solver.assert_and_track(
                        z3.And(z3.Implies(a, z3.Not(b)), z3.Implies(b, z3.Not(a))),
                        etiqueta,
                    )

        if contrarias:
            self._cache_solver[clave_cache] = (solver, nombres)
        return solver, nombres

    def es_consistente(self, escenario: Escenario, fecha: date | None = None) -> bool:
        solver, _ = self.solver(escenario, fecha)
        return bool(solver.check() == z3.sat)

    def core_contradiccion(
        self, escenario: Escenario, fecha: date | None = None
    ) -> list[str]:
        solver, nombres = self.solver(escenario, fecha)
        if solver.check() != z3.unsat:
            return []
        reglas: list[str] = []
        for expresion in solver.unsat_core():
            nombre = str(expresion)
            if nombre in nombres and nombres[nombre] not in reglas:
                reglas.append(nombres[nombre])
        return reglas

    def mecanismo_prevalencia(self, a: Disposicion, b: Disposicion) -> str | None:
        for relacion in a.relaciones:
            if relacion.destino == b.id and relacion.tipo in RELACIONES_PREVALENCIA:
                return f"{relacion.tipo}: {relacion.nota}"
        for relacion in b.relaciones:
            if relacion.destino == a.id and relacion.tipo in RELACIONES_PREVALENCIA:
                return f"{relacion.tipo}: {relacion.nota}"
        if a.norma.rango != b.norma.rango:
            if rango_superior(a.norma.rango, b.norma.rango):
                return f"jerarquia: {a.norma.rango} > {b.norma.rango}"
            if rango_superior(b.norma.rango, a.norma.rango):
                return f"jerarquia: {b.norma.rango} > {a.norma.rango}"
        return None

    # ------------------------------------------------------------------
    # Comprobaciones simbólicas sobre guardas
    # ------------------------------------------------------------------
    def guarda(self, disposicion: Disposicion) -> Formula:
        partes = [disposicion.supuesto.formula]
        partes.extend(c.formula for c in disposicion.condiciones)
        base = _conjuncion(partes)
        if not disposicion.excepciones:
            return base
        negadas = [
            Formula.model_validate({"not": e.formula.a_dict()})
            for e in disposicion.excepciones
        ]
        return _conjuncion([base, *negadas])

    def supuesto_sin_excepciones(self, disposicion: Disposicion) -> Formula:
        return self.guarda(disposicion)

    def guarda_satisfacible(self, disposicion: Disposicion) -> bool:
        return formula_satisfacible(self.guarda(disposicion))

    def supuesto_absorbido(self, disposicion: Disposicion) -> bool:
        if not disposicion.excepciones:
            return False
        negadas = [
            Formula.model_validate({"not": e.formula.a_dict()})
            for e in disposicion.excepciones
        ]
        return not formula_satisfacible(_conjuncion(negadas))


def rango_superior(a: str, b: str) -> bool:
    try:
        return ORDEN_RANGO.index(a) < ORDEN_RANGO.index(b)
    except ValueError:
        return False


def _subsunciones_por_defecto() -> list[Subsuncion]:
    """Carga las subsunciones del vocabulario del repositorio, si existe.

    El vocabulario vive fuera del corpus (``vocabulario/``); en una instalación
    sin repositorio simplemente no hay subsunciones declaradas.
    """
    raiz = Path(__file__).resolve().parents[3]
    if not (raiz / "vocabulario" / "rgc.yaml").exists():
        return []
    return cargar_subsunciones(raiz)
