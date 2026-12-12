"""Vocabulario cerrado: carga, fusión de extensiones y lint del propio vocabulario."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

NOMBRE_OK = re.compile(r"^[a-z][a-z0-9_]*$")
CONECTORES = ("_y_", "_o_", "_si_", "_cuando_", "_salvo_", "_siempre_", "_aunque_", "_mientras_", "_ni_")
MAX_TOKENS = 5


@dataclass
class Vocab:
    sorts: dict[str, str | None] = field(default_factory=dict)
    enums: dict[str, Any] = field(default_factory=dict)
    funciones: dict[str, dict[str, Any]] = field(default_factory=dict)
    predicados: dict[str, dict[str, Any]] = field(default_factory=dict)
    acciones: dict[str, dict[str, Any]] = field(default_factory=dict)
    tipos_contenido: list[str] = field(default_factory=list)
    alias: dict[str, str] = field(default_factory=dict)
    errores: list[str] = field(default_factory=list)
    avisos: list[str] = field(default_factory=list)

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
    for k, val in (datos.get("alias") or {}).items():
        v.alias[k] = val


def cargar_vocab(raiz: Path) -> Vocab:
    v = Vocab()
    nucleo = raiz / "vocabulario" / "rgc.yaml"
    _fusionar(v, yaml.safe_load(nucleo.read_text(encoding="utf-8")), "rgc.yaml")
    for f in sorted((raiz / "vocabulario" / "extensiones").glob("*.yaml")):
        _fusionar(v, yaml.safe_load(f.read_text(encoding="utf-8")) or {}, f.name)
    al = raiz / "vocabulario" / "alias.yaml"
    if al.exists():
        v.alias.update(yaml.safe_load(al.read_text(encoding="utf-8")) or {})
    lint_vocab(v)
    return v


def _lint_nombre(v: Vocab, tipo: str, nombre: str) -> None:
    if not NOMBRE_OK.match(nombre):
        v.errores.append(f"{tipo} '{nombre}': solo [a-z0-9_] ASCII, empieza por letra")
    if nombre.startswith("no_") or "_no_" in nombre or nombre.startswith("sin_"):
        v.errores.append(f"{tipo} '{nombre}': la negación no va en el nombre (usa 'not' o la modalidad)")
    if any(c in nombre + "_" for c in CONECTORES):
        v.errores.append(f"{tipo} '{nombre}': contiene conector lógico; descompón en átomos")
    if len(nombre.split("_")) > MAX_TOKENS:
        v.errores.append(f"{tipo} '{nombre}': más de {MAX_TOKENS} palabras; probablemente no es atómico")
    if re.search(r"\d", nombre):
        v.errores.append(f"{tipo} '{nombre}': sin números en el nombre; usa una función numérica")


def lint_vocab(v: Vocab) -> None:
    for s, padre in v.sorts.items():
        if padre is not None and padre not in v.sorts:
            v.errores.append(f"sort '{s}': padre '{padre}' no declarado")
    for tipo, d in (("predicado", v.predicados), ("accion", v.acciones), ("funcion", v.funciones)):
        for nombre, spec in d.items():
            _lint_nombre(v, tipo, nombre)
            if "def" not in spec or not str(spec["def"]).strip():
                v.errores.append(f"{tipo} '{nombre}': falta 'def'")
            for a in spec.get("args", []):
                if not v.sort_existe(a):
                    v.errores.append(f"{tipo} '{nombre}': sort/enum '{a}' no declarado")
    for nombre, spec in v.funciones.items():
        if "unidad" not in spec:
            v.errores.append(f"funcion '{nombre}': falta 'unidad'")
    for k, val in v.alias.items():
        if val not in v.predicados and val not in v.acciones and val not in v.funciones:
            v.errores.append(f"alias '{k}' -> '{val}': destino no existe")
    comunes = set(v.predicados) & set(v.acciones)
    for c in comunes:
        v.errores.append(f"'{c}' es a la vez predicado y acción")
