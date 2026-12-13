"""Consolida las extensiones en el núcleo: un único vocabulario.

    python -m auditoria.autoria.consolidar            # informe: qué se puede fundir y qué no
    python -m auditoria.autoria.consolidar --aplicar  # funde en rgc.yaml los símbolos limpios y usados

Un símbolo de extensión es FUNDIBLE si no tiene errores del linter (V01-V17) y algún archivo lo usa.
Los demás se listan con sus hallazgos y los símbolos del núcleo más parecidos (misma firma), para
sustituirlos en la formalización por el equivalente canónico.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

import yaml

from auditoria.autoria.vocab import cargar_vocab, contar_uso
from auditoria.autoria.vocab_lint import GENERICAS, STOP, _sin_acentos, _stem

CATS = ("funciones", "predicados", "acciones")
ORDEN = ("sorts", "enums", "funciones", "predicados", "acciones", "tipos_contenido")


def _toks(n: str) -> set[str]:
    return {_stem(t) for t in n.split("_") if _sin_acentos(t) not in STOP | GENERICAS}


def parecidos(v: Any, cat: str, nombre: str, k: int = 3) -> list[tuple[str, float]]:
    spec = getattr(v, cat)[nombre]
    a = _toks(nombre)
    out = []
    for n, s in getattr(v, cat).items():
        if n == nombre or v.origen.get((cat, n), "rgc.yaml") != "rgc.yaml":
            continue
        if s.get("args") != spec.get("args"):
            continue
        b = _toks(n)
        if a and b:
            out.append((n, len(a & b) / len(a | b)))
    return sorted(out, key=lambda x: -x[1])[:k]


def _linea(nombre: str, spec: dict[str, Any]) -> str:
    partes = [f"args: [{', '.join(spec.get('args', []))}]"]
    if "unidad" in spec:
        partes.append(f"unidad: {spec['unidad']}")
    partes.append("def: " + json.dumps(spec["def"], ensure_ascii=False))
    if spec.get("lint_ok"):
        partes.append("lint_ok: " + json.dumps(spec["lint_ok"], ensure_ascii=False))
    return f"  {nombre}: {{{', '.join(partes)}}}"


def _insertar(lineas: list[str], cat: str, nuevas: list[str]) -> None:
    idx = next(i for i, linea in enumerate(lineas) if linea.startswith(cat + ":"))
    sig = next((i for i, linea in enumerate(lineas) if i > idx and re.match(r"^[a-z_]+:", linea)), len(lineas))
    while sig - 1 > idx and (not lineas[sig - 1].strip() or lineas[sig - 1].lstrip().startswith("#")):
        sig -= 1
    lineas[sig:sig] = nuevas


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", default=".")
    ap.add_argument("--aplicar", action="store_true")
    a = ap.parse_args(argv)
    raiz = Path(a.raiz)
    v = cargar_vocab(raiz)
    uso = contar_uso(raiz)
    hall: dict[str, list[Any]] = {}
    for h in v.hallazgos:
        hall.setdefault(h.nombre, []).append(h)
    fundibles: dict[str, dict[str, Any]] = {c: {} for c in CATS}
    pendientes: dict[str, list[str]] = {}
    for (cat, n), origen in sorted(v.origen.items()):
        if origen == "rgc.yaml" or cat not in CATS:
            continue
        errs = [h for h in hall.get(n, []) if h.sev == "E" or h.regla in ("V07", "V10")]
        if not errs and uso.get(n, 0) > 0:
            fundibles[cat][n] = getattr(v, cat)[n]
        else:
            print(f"✗ {cat[:-1]} {n} [{origen}] usos={uso.get(n, 0)}")
            for h in errs:
                print(f"    [{h.regla}] {h.msg[:150]}")
            for p, s in parecidos(v, cat, n):
                if s >= 0.3:
                    print(f"    ≈ núcleo: {p} ({s:.0%})")
            pendientes.setdefault(origen, []).append(n)
    n_f = sum(len(d) for d in fundibles.values())
    print(f"\nfundibles: {n_f} · pendientes: {sum(len(x) for x in pendientes.values())}")
    if not a.aplicar:
        return 0
    nucleo = raiz / "vocabulario" / "rgc.yaml"
    lineas = nucleo.read_text(encoding="utf-8").split("\n")
    for cat in CATS:
        if fundibles[cat]:
            _insertar(lineas, cat, ["  # --- incorporados desde extensiones ---"] +
                      [_linea(n, s) for n, s in sorted(fundibles[cat].items())])
    nucleo.write_text("\n".join(lineas), encoding="utf-8")
    for f in sorted((raiz / "vocabulario" / "extensiones").glob("*.yaml")):
        datos = yaml.safe_load(f.read_text(encoding="utf-8")) or {}
        for c in CATS:
            for n in list(datos.get(c) or {}):
                if n in fundibles[c]:
                    del datos[c][n]
        resto = sum(len(datos.get(c) or {}) for c in CATS)
        if resto == 0 and not datos.get("enums") and not datos.get("enums_ampliar"):
            f.unlink()
            print(f"extensión {f.name} fundida y eliminada")
        else:
            f.write_text(yaml.safe_dump(datos, allow_unicode=True, sort_keys=False), encoding="utf-8")
            print(f"extensión {f.name}: quedan {resto} símbolos")
    return 0


if __name__ == "__main__":
    sys.exit(main())
