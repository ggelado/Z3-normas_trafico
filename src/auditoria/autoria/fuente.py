"""Preparación de las unidades de texto del BOE (artículos, disposiciones, anexos)."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

ORDINALES = {
    "primera": 1, "segunda": 2, "tercera": 3, "cuarta": 4, "quinta": 5,
    "sexta": 6, "séptima": 7, "octava": 8, "novena": 9, "décima": 10, "única": "unica",
}


def _slug(encabezado: str, bloque: str, anexo: str | None) -> str:
    h = encabezado
    m = re.match(r"Artículo (\d+)(?: (bis|ter|quater))?\b", h) or re.match(r"Artículo (único)\b", h)
    if m:
        n = m.group(1).replace("único", "unico")
        suf = f"-{m.group(2)}" if m.lastindex and m.lastindex >= 2 and m.group(2) else ""
        base = f"art-{n}{suf}"
    else:
        m = re.match(r"Disposición (adicional|transitoria|derogatoria|final) (\w+)", h)
        if m:
            tipo = {"adicional": "da", "transitoria": "dt", "derogatoria": "dd", "final": "df"}[m.group(1)]
            base = f"{tipo}-{ORDINALES[m.group(2)]}"
        else:
            m = re.match(r"ANEXO (\w+)", h)
            base = f"anexo-{ {'I':1,'II':2,'III':3,'IV':4}[m.group(1)] }" if m else re.sub(r"\W+", "-", h.lower())[:30]
    if bloque == "rd":
        return f"rd-{base}"
    if anexo == "ANEXO II":
        return f"a2-{base}"
    return base


HISTORIAL = re.compile(r"^(Última actualización|Modificación|Texto original|Redacción|Corrección)[^.]*publicad[ao] el")


def _fecha(txt: str) -> str | None:
    m = re.search(r"en vigor a partir del (\d{2})/(\d{2})/(\d{4})", txt)
    return f"{m.group(3)}-{m.group(2)}-{m.group(1)}" if m else None


def preparar(crudo: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Asigna slug y trocea el Anexo I en dos partes manejables."""
    salida: list[dict[str, Any]] = []
    bloque = "rd"
    for u in crudo:
        h = u["encabezado"]
        if h.startswith("Artículo 1. Ámbito"):
            bloque = "reglamento"
        anexo = u["contexto"].get("anexo_num")
        if not u["parrafos"]:
            continue
        slug = _slug(h, bloque, anexo)
        normativos = [p for p in u["parrafos"] if not HISTORIAL.match(p)]
        historial = [p for p in u["parrafos"] if HISTORIAL.match(p)]
        u = {**u, "parrafos": normativos}
        vigor = next((f for f in map(_fecha, historial) if f), None)
        if vigor is not None and vigor > "2026-12-12":
            vigor = next((f for f in map(_fecha, historial) if f and f <= "2026-12-12"), vigor)
        base = {
            "slug": slug,
            "historial": historial,
            "vigente_desde": vigor,
            "encabezado": h,
            "contexto": u["contexto"],
            "notas": u.get("notas", []),
            "clase": u["clase"],
        }
        if slug == "anexo-1":
            for suf, tr in (("a", slice(0, 123)), ("b", slice(123, None))):
                salida.append({**base, "slug": f"anexo-1-{suf}", "parrafos": u["parrafos"][tr]})
        else:
            salida.append({**base, "parrafos": u["parrafos"]})
    slugs = [s["slug"] for s in salida]
    dup = {s for s in slugs if slugs.count(s) > 1}
    if dup:
        raise ValueError(f"slugs duplicados: {dup}")
    return salida


def cargar_unidades(ruta: Path) -> dict[str, dict[str, Any]]:
    return {u["slug"]: u for u in json.loads(ruta.read_text(encoding="utf-8"))}
