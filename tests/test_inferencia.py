"""Pruebas de la inferencia por subsunción (general ↔ particular).

Cubren el caso positivo (se deriva el hecho general), el negativo (no se
inventan hechos) y el límite (cadenas y ciclos terminan en punto fijo).
"""

from __future__ import annotations

from datetime import date
from pathlib import Path

from auditoria.formal.base import BaseFormal
from auditoria.formal.inferencia import (
    Subsuncion,
    cargar_subsunciones,
    cerrar_hechos,
    construir_subsunciones,
)
from auditoria.modelo.entidades import (
    Corpus,
    Disposicion,
    Escenario,
    NormaRef,
    Trazabilidad,
    Universo,
    Version,
)
from auditoria.modelo.formula import Formula

RAIZ = Path(__file__).resolve().parents[1]


def _regla(
    ident: str,
    particular: tuple[str, tuple[str, ...]],
    general: tuple[str, tuple[str, ...]],
    variables: frozenset[str],
) -> Subsuncion:
    return Subsuncion(
        id=ident,
        particular=particular,
        general=general,
        variables=variables,
        justificacion="prueba",
    )


def test_cierre_por_valor_de_enum() -> None:
    reglas = cargar_subsunciones(RAIZ)
    hechos = {"tiene_tipo_via(v1,autopista)"}
    cerrados = cerrar_hechos(hechos, reglas)
    assert "tiene_tipo_via(v1,via_para_automoviles)" in cerrados


def test_cierre_por_predicado() -> None:
    reglas = cargar_subsunciones(RAIZ)
    cerrados = cerrar_hechos({"es_automovil(v2)"}, reglas)
    assert "es_vehiculo_a_motor(v2)" in cerrados


def test_no_infiere_sin_subsuncion() -> None:
    reglas = cargar_subsunciones(RAIZ)
    cerrados = cerrar_hechos({"tiene_tipo_via(v1, via_urbana)"}, reglas)
    assert cerrados == {"tiene_tipo_via(v1, via_urbana)"}


def test_cadena_hasta_punto_fijo() -> None:
    reglas = [
        _regla("A", ("p", ("x",)), ("q", ("x",)), frozenset({"x"})),
        _regla("B", ("q", ("x",)), ("r", ("x",)), frozenset({"x"})),
    ]
    assert cerrar_hechos({"p(a)"}, reglas) == {"p(a)", "q(a)", "r(a)"}


def test_ciclo_termina() -> None:
    reglas = [
        _regla("A", ("p", ("x",)), ("q", ("x",)), frozenset({"x"})),
        _regla("B", ("q", ("x",)), ("p", ("x",)), frozenset({"x"})),
    ]
    assert cerrar_hechos({"p(a)"}, reglas) == {"p(a)", "q(a)"}


def test_variable_no_ligada_es_error() -> None:
    definiciones = [
        {
            "id": "S-X",
            "tipo": "predicado",
            "variables": ["x", "y"],
            "particular": {"pred": "p", "args": ["x"]},
            "general": {"pred": "q", "args": ["x", "y"]},
            "justificacion": "prueba",
        }
    ]
    predicados = {"p": {"args": ["Entidad"]}, "q": {"args": ["Entidad", "Entidad"]}}
    reglas, errores = construir_subsunciones(definiciones, {}, predicados)
    assert reglas == []
    assert any("no ligadas" in e for e in errores)


def test_falta_justificacion_es_error() -> None:
    definiciones = [
        {
            "id": "S-Y",
            "tipo": "predicado",
            "variables": ["x"],
            "particular": {"pred": "p", "args": ["x"]},
            "general": {"pred": "q", "args": ["x"]},
        }
    ]
    predicados = {"p": {"args": ["Entidad"]}, "q": {"args": ["Entidad"]}}
    _, errores = construir_subsunciones(definiciones, {}, predicados)
    assert any("justificacion" in e for e in errores)


def _corpus_minimo(supuesto: Formula) -> Corpus:
    norma = NormaRef(
        id="ES-RD-1428-2003",
        titulo="Reglamento General de Circulación",
        rango="reglamento",
        boe_ref="BOE-A-2003-23514",
    )
    version = Version(version_id="2003", valid_from=date(2003, 12, 23))
    trazabilidad = Trazabilidad(
        fuente="prueba",
        url="https://example.test",
        fecha_consulta=date(2026, 1, 1),
        fragmento="prueba",
        hash_texto="sha256:" + "a" * 64,
    )
    disposicion = Disposicion(
        id="art-1.1",
        norma=norma,
        unidad="articulo",
        texto_original="prueba",
        version=version,
        sujeto=[{"variable": "v1", "sort": "Vehiculo"}],
        supuesto={"descripcion": "prueba", "formula": supuesto},
        consecuencia={"descripcion": "prueba", "accion": "circular_por"},
        modalidad="obligacion",
        estado_revision="propuesta_ia",
        trazabilidad=trazabilidad,
    )
    escenario = Escenario(
        id="e1",
        descripcion="hecho específico",
        hechos=["es_automovil(v1)"],
    )
    return Corpus(
        nombre="prueba",
        disposiciones=[disposicion],
        universo=Universo(id="u1", descripcion="prueba", escenarios=[escenario]),
    )


def test_base_formal_aplica_norma_general_con_hecho_particular() -> None:
    reglas = cargar_subsunciones(RAIZ)
    supuesto = Formula.model_validate({"pred": "es_vehiculo_a_motor", "args": ["v1"]})
    corpus = _corpus_minimo(supuesto)
    base = BaseFormal(corpus, date(2026, 1, 1), subsunciones=reglas)
    assert [r.id for r in base.aplicables(corpus.universo.escenarios[0])] == ["art-1.1"]


def test_base_formal_sin_subsunciones_no_aplica() -> None:
    supuesto = Formula.model_validate({"pred": "es_vehiculo_a_motor", "args": ["v1"]})
    corpus = _corpus_minimo(supuesto)
    base = BaseFormal(corpus, date(2026, 1, 1), subsunciones=[])
    assert base.aplicables(corpus.universo.escenarios[0]) == []
