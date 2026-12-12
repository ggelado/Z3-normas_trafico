"""Expande las formalizaciones compactas a disposiciones canónicas (una por archivo)."""

from __future__ import annotations

import hashlib
import re
import sys
from datetime import date
from pathlib import Path
from typing import Any

import yaml

from auditoria.autoria.fuente import cargar_unidades
from auditoria.autoria.vocab import cargar_vocab
from auditoria.modelo.entidades import Disposicion

URL_BOE = "https://www.boe.es/buscar/act.php?id=BOE-A-2003-23514"
NORMA = {
    "id": "ES-RD-1428-2003",
    "titulo": "Reglamento General de Circulación (RD 1428/2003)",
    "rango": "reglamento",
    "naturaleza_juridica": "real decreto",
    "ambito": "estado",
    "boe_ref": "BOE-A-2003-23514",
}
TAUT = {"pred": "tautologia", "args": []}


def _unidad_tipo(slug: str, cubre_todo: bool) -> str:
    m = re.match(r"(?:rd-)?(da|dt|dd|df)-", slug)
    if m:
        return m.group(1)
    if slug.startswith("anexo"):
        return "anexo"
    return "articulo" if cubre_todo else "apartado"


def expandir(slug: str, u: dict[str, Any], d: dict[str, Any], hoy: date) -> dict[str, Any]:
    ps = d["parrafos"]
    texto = "\n".join(u["parrafos"][i] for i in ps)
    mod = d["modalidad"]
    refs = sorted(set(re.findall(r"BOE-A-\d{4}-\d+", " ".join(u.get("notas", [])))))
    sup = d.get("supuesto") or TAUT
    desc = d.get("descripcion") or u["encabezado"]
    if mod == "ninguna":
        consecuencia: dict[str, Any] = {"descripcion": desc, "accion": "ninguna"}
    elif "accion" in d["consecuencia"]:
        c = d["consecuencia"]
        consecuencia = {"descripcion": desc, "accion": c["accion"],
                        "formula": {"pred": c["accion"], "args": c.get("args", [])}}
    else:
        consecuencia = {"descripcion": desc, "formula": d["consecuencia"]["estado"]}
    hip = [
        {"id": f"H-{slug}-{d['id']}-{k + 1:02d}", "descripcion": h, "estado": "propuesta"}
        for k, h in enumerate(d.get("hipotesis") or [])
    ]
    hip.append({
        "id": f"H-{slug}-{d['id']}-00",
        "descripcion": "Formalización propuesta por IA sobre el texto consolidado del BOE; pendiente de validación jurídica humana.",
        "estado": "propuesta",
    })
    out: dict[str, Any] = {
        "id": f"RGC-{slug}-{d['id']}",
        "naturaleza": "norma",
        "norma": NORMA,
        "unidad": _unidad_tipo(slug, len(ps) == len(u["parrafos"])),
        "texto_original": texto,
        "version": {
            "version_id": f"v-{(u.get('vigente_desde') or '2004-01-23').replace('-', '')}",
            "publicacion": "2003-12-23",
            "entrada_vigor": "2004-01-23",
            "valid_from": u.get("vigente_desde") or "2004-01-23",
            "valid_to": None,
            "modificada_por": refs,
        },
        "sujeto": [{"rol": d.get("sujeto") or "Entidad", "descripcion": d.get("sujeto") or "no aplica"}],
        "supuesto": {"descripcion": desc, "formula": sup},
        "condiciones": [],
        "consecuencia": consecuencia,
        "modalidad": mod,
        "excepciones": [
            {"id": e["id"], "descripcion": e["descripcion"], "formula": e["formula"], "fuente": u["encabezado"]}
            for e in (d.get("excepciones") or [])
        ],
        "relaciones": [
            {"tipo": r["tipo"], "destino": f"RGC-{r['destino'].split('/')[0]}", "nota": r["nota"]}
            for r in (d.get("relaciones") or [])
        ],
        "habilitacion": None,
        "calificacion": None,
        "sancion": None,
        "perdida_puntos": None,
        "hipotesis": hip,
        "estado_revision": "propuesta_ia",
        "trazabilidad": {
            "fuente": "BOE",
            "url": URL_BOE,
            "fecha_consulta": hoy.isoformat(),
            "fragmento": f"{u['encabezado']} · párrafos {ps}",
            "hash_texto": "sha256:" + hashlib.sha256(texto.encode("utf-8")).hexdigest(),
        },
    }
    if mod == "ninguna":
        out["hipotesis"][-1]["descripcion"] += f" Contenido no deóntico: {d.get('tipo_contenido')}."
    return out


def main(argv: list[str] | None = None) -> int:
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("--raiz", default=".")
    ap.add_argument("--fecha", default="2026-12-12")
    a = ap.parse_args(argv)
    raiz = Path(a.raiz)
    unidades = cargar_unidades(raiz / "corpus/rgc/fuente/unidades.json")
    destino = raiz / "corpus/rgc/disposiciones"
    destino.mkdir(parents=True, exist_ok=True)
    for viejo in destino.glob("*.yaml"):
        viejo.unlink()
    hoy = date.fromisoformat(a.fecha)
    n = 0
    fallos = 0
    for f in sorted((raiz / "corpus/rgc/formalizacion").glob("*.yaml")):
        datos = yaml.safe_load(f.read_text(encoding="utf-8"))
        slug = datos["unidad"]
        for d in datos["disposiciones"]:
            out = expandir(slug, unidades[slug], d, hoy)
            try:
                Disposicion.model_validate(out)
            except Exception as exc:  # noqa: BLE001 - se informa y se sigue
                print(f"ERROR pydantic {out['id']}: {exc}")
                fallos += 1
                continue
            (destino / f"{out['id']}.yaml").write_text(
                yaml.safe_dump(out, allow_unicode=True, sort_keys=False, width=100), encoding="utf-8")
            n += 1
    print(f"{n} disposiciones generadas, {fallos} fallos de validación")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
