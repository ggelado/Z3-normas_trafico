"""Genera docs/guias/04-catalogo-vocabulario.md desde vocabulario/rgc.yaml (no editar a mano)."""

from __future__ import annotations

import sys
from pathlib import Path

from auditoria.autoria.vocab import cargar_vocab
from auditoria.autoria.vocab_lint import REGLAS


def generar(raiz: Path) -> str:
    v = cargar_vocab(raiz, con_uso=False)
    o: list[str] = ["# 04 · Catálogo del vocabulario (generado)", "",
                    "> Generado por `python -m auditoria.autoria.catalogo`. No lo edites: cambia " +
                    "`vocabulario/rgc.yaml`.",
                    "> Busca aquí ANTES de crear un símbolo. Si no existe, mira primero si es un valor de enum.", "",
                    f"Resumen: {len(v.sorts)} sorts · {len(v.enums)} enums · {len(v.funciones)} funciones · "
                    f"{len(v.predicados)} predicados · {len(v.acciones)} acciones.", "", "## 1. Sorts (tipos)", "",
                    "| Sort | Hereda de |", "|---|---|"]
    o += [f"| `{s}` | {('`' + p + '`') if p else '—'} |" for s, p in v.sorts.items()]
    o += ["", "## 2. Enums (valores cerrados)", ""]
    usado: dict[str, list[str]] = {}
    for n, s in v.predicados.items():
        for a in s.get("args", []):
            if a in v.enums:
                usado.setdefault(a, []).append(n)
    for e, val in v.enums.items():
        vs = f"patrón `{val['patron']}`" if isinstance(val, dict) else ", ".join(f"`{x}`" for x in val)
        pr = ", ".join(f"`{p}`" for p in usado.get(e, [])) or "—"
        o += [f"### {e}", "", vs, "", f"Se usa en: {pr}", ""]
    o += [
        "## 3. Funciones numéricas (solo dentro de `cmp`)",
        "",
        "| Función | Args | Unidad | Significado |",
        "|---|---|---|---|",
    ]
    o += [f"| `{n}` | {', '.join(s['args'])} | {s['unidad']} | {s['def']} |" for n, s in v.funciones.items()]
    o += ["", "## 4. Predicados de estado", "", "| Predicado | Args | Significado |", "|---|---|---|"]
    o += [f"| `{n}` | {', '.join(s['args']) or '—'} | {s['def']} |" for n, s in v.predicados.items()]
    o += ["", "## 5. Acciones (objeto de la modalidad; 1.er arg = actor)", "",
          "| Acción | Args | Significado |",
          "|---|---|---|"]
    o += [f"| `{n}` | {', '.join(s['args'])} | {s['def']} |" for n, s in v.acciones.items()]
    o += ["", "## 6. Reglas del linter de vocabulario", "", "| Código | Sev. | Regla |", "|---|---|---|"]
    o += [f"| {c} | {'error' if s == 'E' else 'aviso'} | {t} |" for c, (s, t) in REGLAS.items()]
    return "\n".join(o) + "\n"


def main() -> int:
    raiz = Path(".")
    (raiz / "docs/guias/04-catalogo-vocabulario.md").write_text(generar(raiz), encoding="utf-8")
    print("escrito docs/guias/04-catalogo-vocabulario.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
