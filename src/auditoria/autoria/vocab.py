"""Vocabulario cerrado: carga, fusión de extensiones y lint del propio vocabulario."""

from __future__ import annotations

import re
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

NOMBRE_OK = re.compile(r"^[a-z][a-z0-9_]*$")


@dataclass
class Vocab:
    sorts: dict[str, str | None] = field(default_factory=dict)
    enums: dict[str, Any] = field(default_factory=dict)
    funciones: dict[str, dict[str, Any]] = field(default_factory=dict)
    predicados: dict[str, dict[str, Any]] = field(default_factory=dict)
    acciones: dict[str, dict[str, Any]] = field(default_factory=dict)
    tipos_contenido: list[str] = field(default_factory=list)
    alias: dict[str, str] = field(default_factory=dict)
    subsunciones: list[dict[str, Any]] = field(default_factory=list)
    origen: dict[tuple[str, str], str] = field(default_factory=dict)
    errores: list[str] = field(default_factory=list)
    avisos: list[str] = field(default_factory=list)
    hallazgos: list[Any] = field(default_factory=list)
    uso_art: dict[str, set[str]] | None = None
    lint_ok_enums: dict[str, str] = field(default_factory=dict)

    # -- sorts ---------------------------------------------------------
    def es_subsort(self, hijo: str, padre: str) -> bool:
        actual: str | None = hijo
        vistos: set[str] = set()
        while actual is not None and actual not in vistos:
            if actual == padre:
                return True
            vistos.add(actual)
            actual = self.sorts.get(actual)
        return False

    def es_enum(self, nombre: str) -> bool:
        return nombre in self.enums

    def valor_enum_valido(self, enum: str, token: str) -> bool:
        e = self.enums.get(enum)
        if e is None:
            return False
        if isinstance(e, dict):
            return bool(re.match(e["patron"], token)) if "patron" in e else token in e.get("valores", [])
        return token in e

    def sort_existe(self, nombre: str) -> bool:
        return nombre in self.sorts or nombre in self.enums


def _fusionar(v: Vocab, datos: dict[str, Any], origen: str) -> None:
    for clave in ("sorts", "funciones", "predicados", "acciones"):
        destino = getattr(v, clave)
        for k, val in (datos.get(clave) or {}).items():
            if k in destino and destino[k] != val:
                v.errores.append(f"[{origen}] {clave} '{k}' redefinido con firma/def distinta")
            elif k in destino:
                v.avisos.append(f"[{origen}] {clave} '{k}' duplicado idéntico")
            else:
                v.origen[(clave, k)] = origen
            destino[k] = val
    for k, val in (datos.get("enums") or {}).items():
        if k in v.enums and v.enums[k] != val:
            v.errores.append(f"[{origen}] enum '{k}' redefinido")
        v.enums[k] = val
    for k, valores in (datos.get("enums_ampliar") or {}).items():
        if k not in v.enums or isinstance(v.enums[k], dict):
            v.errores.append(f"[{origen}] enums_ampliar: enum '{k}' no existe o es de patrón")
            continue
        for x in valores:
            if x in v.enums[k]:
                v.avisos.append(f"[{origen}] valor '{x}' ya está en enum {k}")
            else:
                v.enums[k].append(x)
    for t in datos.get("tipos_contenido") or []:
        if t not in v.tipos_contenido:
            v.tipos_contenido.append(t)
    for k, val in (datos.get("lint_ok_enums") or {}).items():
        v.lint_ok_enums[k] = val
    for k, val in (datos.get("alias") or {}).items():
        v.alias[k] = val
    for definicion in datos.get("subsunciones") or []:
        if isinstance(definicion, dict):
            copia = dict(definicion)
            copia["_origen"] = origen
            v.subsunciones.append(copia)


def cargar_vocab(raiz: Path, con_uso: bool = True) -> Vocab:
    v = Vocab()
    nucleo = raiz / "vocabulario" / "rgc.yaml"
    _fusionar(v, yaml.safe_load(nucleo.read_text(encoding="utf-8")), "rgc.yaml")
    for f in sorted((raiz / "vocabulario" / "extensiones").glob("*.yaml")):
        _fusionar(v, yaml.safe_load(f.read_text(encoding="utf-8")) or {}, f.name)
    al = raiz / "vocabulario" / "alias.yaml"
    if al.exists():
        v.alias.update(yaml.safe_load(al.read_text(encoding="utf-8")) or {})
    v.uso_art = usos_por_unidad(raiz) if con_uso else None
    lint_vocab(v, contar_uso(raiz) if con_uso else None, v.uso_art)
    return v


def usos_por_unidad(raiz: Path) -> dict[str, set[str]]:
    """Para cada símbolo (pred/accion/fn), el conjunto de unidades (artículos) que lo usan."""
    out: dict[str, set[str]] = {}

    def rec(x: Any, unidad: str) -> None:
        if isinstance(x, dict):
            for k in ("pred", "accion", "fn"):
                if isinstance(x.get(k), str):
                    out.setdefault(x[k], set()).add(unidad)
            for y in x.values():
                rec(y, unidad)
        elif isinstance(x, list):
            for y in x:
                rec(y, unidad)

    for f in sorted((raiz / "corpus" / "rgc" / "formalizacion").glob("*.yaml")):
        try:
            rec(yaml.safe_load(f.read_text(encoding="utf-8")), f.stem)
        except yaml.YAMLError:
            continue
    return out


def contar_uso(raiz: Path) -> Counter[str]:
    """Apariciones de cada símbolo (pred/accion/fn) en corpus/rgc/formalizacion/*.yaml."""
    c: Counter[str] = Counter()

    def rec(x: Any) -> None:
        if isinstance(x, dict):
            for k in ("pred", "accion", "fn"):
                if isinstance(x.get(k), str):
                    c[x[k]] += 1
            for y in x.values():
                rec(y)
        elif isinstance(x, list):
            for y in x:
                rec(y)

    for f in sorted((raiz / "corpus" / "rgc" / "formalizacion").glob("*.yaml")):
        try:
            rec(yaml.safe_load(f.read_text(encoding="utf-8")))
        except yaml.YAMLError:
            continue
    return c


def lint_vocab(v: Vocab, uso: Counter[str] | None = None, uso_art: dict[str, set[str]] | None = None) -> None:
    from auditoria.autoria.vocab_lint import analizar

    for s, padre in v.sorts.items():
        if padre is not None and padre not in v.sorts:
            v.errores.append(f"sort '{s}': padre '{padre}' no declarado")
    for tipo, d in (("predicado", v.predicados), ("accion", v.acciones), ("funcion", v.funciones)):
        for nombre, spec in d.items():
            if "def" not in spec or not str(spec["def"]).strip():
                v.errores.append(f"{tipo} '{nombre}': falta 'def'")
            for a in spec.get("args", []):
                if not v.sort_existe(a):
                    v.errores.append(f"{tipo} '{nombre}': sort/enum '{a}' no declarado")
            if "lint_ok" in spec and not re.search(r"V\d{2}\s+\S", str(spec["lint_ok"])):
                v.errores.append(
                    f"{tipo} '{nombre}': lint_ok necesita código y motivo "
                    f"(p. ej. 'V04 lo define la norma')")
    for nombre, spec in v.funciones.items():
        if "unidad" not in spec:
            v.errores.append(f"funcion '{nombre}': falta 'unidad'")
    for k, val in v.alias.items():
        if val not in v.predicados and val not in v.acciones and val not in v.funciones:
            v.errores.append(f"alias '{k}' -> '{val}': destino no existe")
    for c in set(v.predicados) & set(v.acciones):
        v.errores.append(f"'{c}' es a la vez predicado y acción")
    vistos: set[tuple[str, str]] = set()
    for h in analizar(v, v.origen, uso, uso_art):
        clave = (h.regla, h.nombre)
        if clave in vistos:
            continue
        vistos.add(clave)
        (v.errores if h.sev == "E" else v.avisos).append(h.texto())

    from auditoria.formal.inferencia import validar_subsunciones

    v.errores.extend(validar_subsunciones(v.subsunciones, v.enums, v.predicados))

    v.hallazgos = [h for h in analizar(v, v.origen, uso, uso_art)]
