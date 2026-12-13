"""Regresión del linter de vocabulario: el núcleo está limpio y los símbolos malos de otra IA se detectan."""
import json
from pathlib import Path

from auditoria.autoria.vocab import _fusionar, cargar_vocab
from auditoria.autoria.vocab_lint import analizar

RAIZ = Path(__file__).resolve().parents[1]


def test_nucleo_sin_errores():
    v = cargar_vocab(RAIZ)
    assert v.errores == []


def test_detecta_simbolos_de_otra_ia():
    v = cargar_vocab(RAIZ, con_uso=False)
    fx = json.loads((RAIZ / "tests/fixtures/simbolos_otra_ia.json").read_text(encoding="utf-8"))
    ok = set(v.sorts) | set(v.enums)
    pred = {n: {"args": [a for a in d["args"] if a in ok] or ["Entidad"], "def": d["def"]}
            for n, d in fx.items() if n not in v.predicados}
    _fusionar(v, {"predicados": pred}, "otra_ia.yaml")
    err = {h.nombre for h in analizar(v, v.origen, None) if h.origen == "otra_ia.yaml" and h.sev == "E"}
    assert len(err) / len(pred) >= 0.95


def test_lint_ok_exige_motivo():
    v = cargar_vocab(RAIZ, con_uso=False)
    v.predicados["es_x_prueba"] = {"args": ["Vehiculo"], "def": "prueba de lint ok", "lint_ok": "V04"}
    from auditoria.autoria.vocab import lint_vocab
    v.errores.clear()
    lint_vocab(v)
    assert any("lint_ok" in e for e in v.errores)
