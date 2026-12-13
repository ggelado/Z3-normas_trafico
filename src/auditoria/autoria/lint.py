"""Linter de formalizaciones compactas (corpus/rgc/formalizacion/*.yaml)."""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, TypedDict

import yaml

from auditoria.autoria.fuente import cargar_unidades
from auditoria.autoria.vocab import Vocab, cargar_vocab

MODALIDADES = {"obligacion", "prohibicion", "permiso", "derecho", "facultad", "exencion",
               "sancion", "competencia", "ninguna"}
OPS = {"<", "<=", ">", ">=", "==", "!="}
RELACIONES = {"remision", "excepcion_de", "especialidad", "desarrollo", "complemento",
              "supletoriedad", "habilitacion", "modificacion", "desplazamiento", "concordancia"}
CLAVES_DISP = {"id", "parrafos", "variables", "modalidad", "tipo_contenido", "sujeto", "descripcion",
               "supuesto", "consecuencia", "excepciones", "relaciones", "hipotesis"}
PATRON_SALVO = re.compile(r"\b(salvo|excepto|exceptuando|no ser[aá]n? de aplicaci[oó]n|a menos que|"
                          r"con excepci[oó]n)\b", re.I)
PATRON_NUM = re.compile(r"\d+(?:[.,]\d+)?\s*(km/h|kil[oó]metros|metros|\bm\b|\bkg\b|kilogramos|\bt\b|toneladas|"
                        r"cent[ií]metros|\bcm\b|miligramos|gramos|a[nñ]os|minutos|horas|d[ií]as|%|por ciento|"
                        r"litros)", re.I)
PATRON_RELEGADO = re.compile(r"(se (incluye|deja|mantiene|anota) como (una )?nota|no se (formaliza|modela|representa)|"
                             r"se omite|queda fuera|se deja fuera|fuera del alcance)", re.I)
PATRON_VERBO_ACCION = re.compile(r"^[a-z]+(ar|er|ir|ír)(_|$)")


@dataclass
class Informe:
    errores: list[str] = field(default_factory=list)
    avisos: list[str] = field(default_factory=list)

    def e(self, ctx: str, msg: str) -> None:
        self.errores.append(f"{ctx}: {msg}")

    def a(self, ctx: str, msg: str) -> None:
        self.avisos.append(f"{ctx}: {msg}")


def _termino_ok(v: Vocab, rep: Informe, ctx: str, arg: Any, sort: str, variables: dict[str, str]) -> None:
    if isinstance(arg, bool):
        rep.e(ctx, f"argumento booleano {arg!r}")
        return
    if isinstance(arg, (int, float)):
        rep.e(ctx, f"número {arg} como argumento de predicado/acción: usa 'cmp' con una función numérica")
        return
    if not isinstance(arg, str):
        rep.e(ctx, f"argumento no válido {arg!r}")
        return
    if arg in variables:
        if not v.es_enum(sort) and not v.es_subsort(variables[arg], sort):
            rep.e(ctx, f"variable '{arg}' es {variables[arg]} pero se pide {sort}")
        if v.es_enum(sort):
            rep.e(ctx, f"variable '{arg}' en posición de enumeración {sort}; usa un valor constante")
        return
    if v.es_enum(sort):
        if not v.valor_enum_valido(sort, arg):
            rep.e(ctx, f"valor '{arg}' no pertenece al enum {sort}")
        return
    rep.e(ctx, f"término '{arg}' no es variable declarada ni constante de enum ({sort})")


def lint_formula(v: Vocab, rep: Informe, ctx: str, f: Any, variables: dict[str, str], usadas: set[str]) -> None:
    if not isinstance(f, dict):
        rep.e(ctx, f"fórmula debe ser un mapa, es {type(f).__name__}")
        return
    ops = [k for k in ("pred", "and", "or", "not", "cmp") if k in f]
    extra = set(f) - {"pred", "args", "and", "or", "not", "cmp"}
    if extra:
        rep.e(ctx, f"claves no permitidas en fórmula: {sorted(extra)}")
    if len(ops) != 1:
        rep.e(ctx, f"la fórmula necesita exactamente un operador (pred/and/or/not/cmp), tiene {ops}")
        return
    if "pred" in f:
        p = f["pred"]
        if p in v.alias:
            rep.e(ctx, f"predicado '{p}' es alias de '{v.alias[p]}'; usa el canónico")
            return
        spec = v.predicados.get(p)
        if spec is None:
            tip = " (¿es una acción? las acciones solo van en 'consecuencia.accion')" if p in v.acciones else ""
            rep.e(ctx, f"predicado '{p}' no está en el vocabulario{tip}")
            return
        args = f.get("args", [])
        if len(args) != len(spec["args"]):
            rep.e(ctx, f"{p} espera {len(spec['args'])} args, recibe {len(args)}")
            return
        for a, s in zip(args, spec["args"], strict=True):
            if isinstance(a, str) and a in variables:
                usadas.add(a)
            _termino_ok(v, rep, f"{ctx}/{p}", a, s, variables)
    elif "and" in f or "or" in f:
        k = "and" if "and" in f else "or"
        if not isinstance(f[k], list) or len(f[k]) < 2:
            rep.e(ctx, f"'{k}' necesita una lista de al menos 2 fórmulas")
            return
        for sub in f[k]:
            lint_formula(v, rep, ctx, sub, variables, usadas)
    elif "not" in f:
        lint_formula(v, rep, ctx, f["not"], variables, usadas)
    else:
        c = f["cmp"]
        if not isinstance(c, dict):
            rep.e(ctx, "cmp debe ser un mapa")
            return
        fn = c.get("fn")
        spec = v.funciones.get(fn) if isinstance(fn, str) else None
        if spec is None:
            rep.e(ctx, f"función numérica '{fn}' no está en el vocabulario")
            return
        if c.get("op") not in OPS:
            rep.e(ctx, f"cmp.op debe ser uno de {sorted(OPS)}")
        if (c.get("valor") is None) == (c.get("contra") is None):
            rep.e(ctx, "cmp necesita exactamente uno de 'valor' o 'contra'")
        if "valor" in c and (isinstance(c["valor"], bool) or not isinstance(c["valor"], (int, float))):
            rep.e(ctx, f"cmp.valor debe ser numérico, es {c['valor']!r}")
        for a, s in zip(c.get("args", []), spec["args"], strict=False):
            if isinstance(a, str) and a in variables:
                usadas.add(a)
            _termino_ok(v, rep, f"{ctx}/cmp:{fn}", a, s, variables)
        if len(c.get("args", [])) != len(spec["args"]):
            rep.e(ctx, f"cmp {fn} espera {len(spec['args'])} args")
        ct = c.get("contra")
        if ct is not None:
            s2 = v.funciones.get(ct.get("fn"))
            if s2 is None:
                rep.e(ctx, f"cmp.contra.fn '{ct.get('fn')}' no existe")
            else:
                if s2["unidad"] != spec["unidad"]:
                    rep.e(ctx, f"cmp compara unidades distintas ({spec['unidad']} vs {s2['unidad']})")
                for a, s in zip(ct.get("args", []), s2["args"], strict=False):
                    if isinstance(a, str) and a in variables:
                        usadas.add(a)
                    _termino_ok(v, rep, f"{ctx}/cmp:{ct['fn']}", a, s, variables)


def _tiene_cmp(f: Any) -> bool:
    if isinstance(f, dict):
        return "cmp" in f or any(_tiene_cmp(x) for x in f.values())
    if isinstance(f, list):
        return any(_tiene_cmp(x) for x in f)
    return False


def lint_archivo(v: Vocab, unidades: dict[str, dict[str, Any]], ruta: Path) -> Informe:
    rep = Informe()
    ctx0 = ruta.name
    try:
        datos = yaml.safe_load(ruta.read_text(encoding="utf-8"))
    except yaml.YAMLError as err_yaml:
        rep.e(ctx0, f"YAML inválido: {err_yaml}")
        return rep
    if not isinstance(datos, dict) or "unidad" not in datos or "disposiciones" not in datos:
        rep.e(ctx0, "debe tener 'unidad' y 'disposiciones'")
        return rep
    slug = datos["unidad"]
    if slug not in unidades:
        rep.e(ctx0, f"unidad '{slug}' no existe en fuente/unidades.json")
        return rep
    if ruta.stem != slug:
        rep.e(ctx0, f"el nombre del archivo debe ser {slug}.yaml")
    u = unidades[slug]
    n = len(u["parrafos"])
    cubiertos: dict[int, str] = {}
    vistas: dict[Any, str] = {}
    ids: set[str] = set()
    for d in datos["disposiciones"]:
        did = str(d.get("id", "?"))
        ctx = f"{slug}/{did}"
        for k in set(d) - CLAVES_DISP:
            rep.e(ctx, f"clave desconocida '{k}'")
        if did in ids:
            rep.e(ctx, "id duplicado")
        ids.add(did)
        if not re.match(r"^[a-z0-9][a-z0-9-]*$", did):
            rep.e(ctx, "id: solo [a-z0-9-]")
        ps = d.get("parrafos")
        if not isinstance(ps, list) or not ps or not all(isinstance(i, int) and 0 <= i < n for i in ps):
            rep.e(ctx, f"'parrafos' debe ser lista de índices 0..{n - 1}")
            ps = []
        for i in ps:
            cubiertos.setdefault(i, did)
        texto = " ".join(u["parrafos"][i] for i in ps)
        mod = d.get("modalidad")
        if mod not in MODALIDADES:
            rep.e(ctx, f"modalidad '{mod}' no válida")
            continue
        huella = (frozenset(ps), mod, repr(d.get("consecuencia")), repr(d.get("supuesto")))
        if huella in vistas:
            rep.e(ctx, f"duplica a '{vistas[huella]}' (mismos párrafos, modalidad, supuesto y consecuencia)")
        vistas[huella] = did
        variables = d.get("variables") or {}
        for var, s in variables.items():
            if not v.sort_existe(s) or v.es_enum(s):
                rep.e(ctx, f"variable '{var}': sort '{s}' no válido")
            if not re.match(r"^[a-z][a-z0-9_]{0,15}$", var):
                rep.e(ctx, f"variable '{var}': nombre no válido")
        usadas: set[str] = set()
        sup = d.get("supuesto")
        cons = d.get("consecuencia")
        if mod == "ninguna":
            tc = d.get("tipo_contenido")
            if tc not in v.tipos_contenido:
                rep.e(ctx, f"modalidad 'ninguna' exige tipo_contenido en {v.tipos_contenido}")
            if cons is not None:
                rep.e(ctx, "modalidad 'ninguna' no lleva 'consecuencia'")
        else:
            if d.get("tipo_contenido"):
                rep.e(ctx, "tipo_contenido solo se usa con modalidad 'ninguna'")
            if sup is None:
                rep.e(ctx, "falta 'supuesto' (usa {pred: tautologia, args: []} si la norma es incondicional)")
            if not isinstance(cons, dict) or ("accion" in cons) == ("estado" in cons):
                rep.e(ctx, "consecuencia necesita exactamente una de 'accion' o 'estado'")
                cons = None
        if sup is not None:
            lint_formula(v, rep, f"{ctx}/supuesto", sup, variables, usadas)
        if isinstance(cons, dict):
            if "accion" in cons:
                nombre = cons["accion"]
                spec = v.acciones.get(nombre) if isinstance(nombre, str) else None
                if not isinstance(nombre, str):
                    rep.e(ctx, "[L01] 'accion' debe ser el NOMBRE de la acción (texto) y 'args' va a su lado: "
                          "`accion: x` + `args: [...]`; no se anida {pred, args}")
                elif spec is None:
                    rep.e(ctx, f"acción '{nombre}' no está en el vocabulario")
                else:
                    args = cons.get("args", [])
                    if len(args) != len(spec["args"]):
                        rep.e(ctx, f"acción {nombre} espera {len(spec['args'])} args, recibe {len(args)}")
                    else:
                        for a, s in zip(args, spec["args"], strict=True):
                            if isinstance(a, str) and a in variables:
                                usadas.add(a)
                            _termino_ok(v, rep, f"{ctx}/accion:{nombre}", a, s, variables)
                if mod not in ("obligacion", "prohibicion", "permiso", "derecho", "facultad",
                               "exencion", "competencia", "sancion"):
                    rep.e(ctx, f"modalidad {mod} incompatible con consecuencia")
            else:
                lint_formula(v, rep, f"{ctx}/estado", cons["estado"], variables, usadas)
        exc = d.get("excepciones") or []
        for j, e in enumerate(exc):
            if not isinstance(e, dict) or not {"id", "descripcion", "formula"} <= set(e):
                rep.e(ctx, f"excepcion {j}: necesita id, descripcion y formula")
                continue
            lint_formula(v, rep, f"{ctx}/exc:{e['id']}", e["formula"], variables, usadas)
        for r in d.get("relaciones") or []:
            if r.get("tipo") not in RELACIONES:
                rep.e(ctx, f"relacion.tipo '{r.get('tipo')}' no válido ({sorted(RELACIONES)})")
            dest = str(r.get("destino", "")).split("/")[0]
            if dest not in unidades:
                rep.e(ctx, f"relacion.destino '{r.get('destino')}' no existe como unidad")
            if not r.get("nota"):
                rep.e(ctx, "relacion sin 'nota'")
        # sujeto
        if mod != "ninguna":
            sj = d.get("sujeto")
            if sj is None or not v.sort_existe(sj):
                rep.e(ctx, f"'sujeto' debe ser un sort del vocabulario (es {sj!r})")
        # variables sin usar
        for var in set(variables) - usadas:
            rep.a(ctx, f"variable '{var}' declarada y no usada")
        # heurísticas de completitud
        if mod != "ninguna":
            cubierta = any(r.get("tipo") in ("excepcion_de", "especialidad", "remision")
                           for r in (d.get("relaciones") or []))
            if PATRON_SALVO.search(texto) and not exc and not cubierta:
                rep.a(ctx, "el texto contiene 'salvo/excepto…' pero no hay 'excepciones'")
            if PATRON_NUM.search(texto) and not (_tiene_cmp(sup) or _tiene_cmp(cons) or _tiene_cmp(exc)):
                rep.a(ctx, "el texto contiene magnitudes numéricas pero la formalización no usa 'cmp'")
            for h in d.get("hipotesis") or []:
                if PATRON_RELEGADO.search(str(h)):
                    rep.a(ctx, "[L19] parte del texto relegada a 'hipotesis' («se modela como nota/no se formaliza…»): "
                          "formalízala en otra disposición o en 'excepciones'")
                    break
            if mod in ("obligacion", "prohibicion", "permiso") and not d.get("descripcion"):
                rep.a(ctx, "falta 'descripcion' (una línea)")
            patron_ind = r"\b(adecuad|razonabl|suficient|peligro|notori|prudent|oportun|necesari)\w*"
            if d.get("hipotesis") is None and re.search(patron_ind, texto, re.I):
                rep.a(ctx, "concepto jurídico indeterminado sin 'hipotesis' que fije la interpretación")
    hip: dict[str, int] = {}
    for d in datos["disposiciones"]:
        for h in d.get("hipotesis") or []:
            hip[str(h)] = hip.get(str(h), 0) + 1
    for h, c in hip.items():
        if c > 1:
            rep.a(ctx0, f"[L20] la misma hipótesis aparece en {c} disposiciones (copia y pega): «{h[:70]}…»")
    huecos = [i for i in range(n) if i not in cubiertos]
    if huecos:
        rep.e(ctx0, f"párrafos sin cubrir: {huecos}")
    return rep


# ============================================================================
# CATEGORÍAS DE PROBLEMAS PARA SARIF
# Cada categoría tiene: código, título base, nivel, tags, helpUri, descripción
# ============================================================================


class CategoriaInfo(TypedDict):
    """Metadatos de una categoría de problema del linter."""

    codigo: str
    titulo: str
    nivel: str
    tags: list[str]
    help: str
    help_uri: str | None


CATEGORIAS_PROBLEMA: dict[str, CategoriaInfo] = {
    "variable_no_usada": {
        "codigo": "V01",
        "titulo": "Variable declarada y no usada",
        "nivel": "warning",
        "tags": ["variable", "unused", "clean-code"],
        "help": "Una variable declarada en `variables` no se utiliza en `supuesto`, "
                "consecuencia o `excepciones`. Revise si la variable sobra o si falta usarla.",
        "help_uri": "https://docs.z3-normas_trafico.org/linter#variable-no-usada",
    },
    "predicado_no_en_vocabulario": {
        "codigo": "V02",
        "titulo": "Predicado no está en el vocabulario",
        "nivel": "error",
        "tags": ["predicado", "vocabulario", "simbolo"],
        "help": "El predicado usado no está definido en `vocabulario/rgc.yaml` ni en "
                "extensiones. Revise la ortografía o añádalo al vocabulario.",
        "help_uri": "https://docs.z3-normas_trafico.org/linter#predicado-no-en-vocabulario",
    },
    "accion_no_en_vocabulario": {
        "codigo": "V03",
        "titulo": "Acción no está en el vocabulario",
        "nivel": "error",
        "tags": ["accion", "vocabulario", "simbolo"],
        "help": "La acción usada en `consecuencia.accion` no está definida en el vocabulario.",
        "help_uri": "https://docs.z3-normas_trafico.org/linter#accion-no-en-vocabulario",
    },
    "valor_enum_invalido": {
        "codigo": "V04",
        "titulo": "Valor de enum inválido",
        "nivel": "error",
        "tags": ["enum", "valor", "vocabulario"],
        "help": "El valor usado no pertenece al enum declarado en `vocabulario/rgc.yaml`.",
        "help_uri": "https://docs.z3-normas_trafico.org/linter#valor-enum-invalido",
    },
    "funcion_no_en_vocabulario": {
        "codigo": "V05",
        "titulo": "Función numérica no está en el vocabulario",
        "nivel": "error",
        "tags": ["funcion", "cmp", "vocabulario"],
        "help": "La función numérica usada en `cmp` no está definida en `vocabulario/rgc.yaml`.",
        "help_uri": "https://docs.z3-normas_trafico.org/linter#funcion-no-en-vocabulario",
    },
    "modalidad_invalida": {
        "codigo": "V06",
        "titulo": "Modalidad no válida",
        "nivel": "error",
        "tags": ["modalidad", "deontica"],
        "help": "La modalidad no es uno de los valores permitidos: obligacion, "
                "prohibicion, permiso, derecho, facultad, exencion, competencia, "
                "sancion, ninguna.",
        "help_uri": "https://docs.z3-normas_trafico.org/linter#modalidad-invalida",
    },
    "modalidad_sin_tipo_contenido": {
        "codigo": "V07",
        "titulo": "Modalidad 'ninguna' sin tipo_contenido",
        "nivel": "error",
        "tags": ["modalidad", "tipo_contenido"],
        "help": "Cuando `modalidad` es 'ninguna', se debe especificar "
                "`tipo_contenido` para clasificar el contenido (definicion, "
                "remision, organizativa, etc.).",
        "help_uri": "https://docs.z3-normas_trafico.org/linter#modalidad-sin-tipo-contenido",
    },
    "modalidad_sin_consecuencia": {
        "codigo": "V08",
        "titulo": "Modalidad deóntica sin consecuencia",
        "nivel": "error",
        "tags": ["modalidad", "consecuencia"],
        "help": "Una modalidad deóntica (obligacion, prohibicion, permiso, etc.) "
                "debe tener una `consecuencia` con `accion` o `estado`.",
        "help_uri": "https://docs.z3-normas_trafico.org/linter#modalidad-sin-consecuencia",
    },
    "modalidad_incompatible_consecuencia": {
        "codigo": "V09",
        "titulo": "Modalidad incompatible con consecuencia",
        "nivel": "error",
        "tags": ["modalidad", "consecuencia"],
        "help": "La modalidad no es compatible con tener una consecuencia de acción o estado.",
        "help_uri": "https://docs.z3-normas_trafico.org/linter#modalidad-incompatible",
    },
    "formula_sin_operador": {
        "codigo": "V10",
        "titulo": "Fórmula sin operador único",
        "nivel": "error",
        "tags": ["formula", "logica"],
        "help": "Cada fórmula lógica debe tener exactamente un operador: pred, and, or, not o cmp.",
        "help_uri": "https://docs.z3-normas_trafico.org/linter#formula-sin-operador",
    },
    "clave_desconocida": {
        "codigo": "V11",
        "titulo": "Clave desconocida en disposición",
        "nivel": "error",
        "tags": ["yaml", "clave", "estructura"],
        "help": "La disposición contiene una clave que no está en el conjunto "
                "permitido: id, parrafos, variables, modalidad, tipo_contenido, "
                "sujeto, descripcion, supuesto, consecuencia, excepciones, "
                "relaciones, hipotesis.",
        "help_uri": "https://docs.z3-normas_trafico.org/linter#clave-desconocida",
    },
    "id_duplicado": {
        "codigo": "V12",
        "titulo": "ID de disposición duplicado",
        "nivel": "error",
        "tags": ["id", "duplicado", "estructura"],
        "help": "Dos disposiciones en el mismo archivo tienen el mismo `id`.",
        "help_uri": "https://docs.z3-normas_trafico.org/linter#id-duplicado",
    },
    "id_formato_invalido": {
        "codigo": "V13",
        "titulo": "ID con formato inválido",
        "nivel": "error",
        "tags": ["id", "formato"],
        "help": "El `id` debe ser minúsculas, números y guiones, comenzando con letra o número: ^[a-z0-9][a-z0-9-]*$",
        "help_uri": "https://docs.z3-normas_trafico.org/linter#id-formato-invalido",
    },
    "parrafos_formato_invalido": {
        "codigo": "V14",
        "titulo": "Párrafos con formato inválido",
        "nivel": "error",
        "tags": ["parrafos", "formato"],
        "help": "`parrafos` debe ser una lista de enteros entre 0 y n-1, donde n "
                "es el número de párrafos del artículo en la fuente.",
        "help_uri": "https://docs.z3-normas_trafico.org/linter#parrafos-formato-invalido",
    },
    "parrafos_sin_cubrir": {
        "codigo": "V15",
        "titulo": "Párrafos sin cubrir",
        "nivel": "error",
        "tags": ["parrafos", "cobertura"],
        "help": "Algunos párrafos del artículo no están cubiertos por ninguna disposición. Todos los "
                "párrafos deben estar formalizados.",
        "help_uri": "https://docs.z3-normas_trafico.org/linter#parrafos-sin-cubrir",
    },
    "salvo_excepto_sin_excepciones": {
        "codigo": "V16",
        "titulo": "Salvo/excepto sin excepciones",
        "nivel": "warning",
        "tags": ["salvo", "excepto", "excepciones", "texto-legal"],
        "help": "El texto legal contiene 'salvo' o 'excepto' pero la formalización no tiene el campo "
                "`excepciones`. Revise si se debe añadir una excepción.",
        "help_uri": "https://docs.z3-normas_trafico.org/linter#salvo-excepto-sin-excepciones",
    },
    "magnitud_sin_cmp": {
        "codigo": "V17",
        "titulo": "Magnitud numérica sin cmp",
        "nivel": "warning",
        "tags": ["numerico", "cmp", "magnitud"],
        "help": "El texto contiene magnitudes numéricas pero la formalización no usa `cmp` para expresar "
                "la relación numérica.",
        "help_uri": "https://docs.z3-normas_trafico.org/linter#magnitud-sin-cmp",
    },
    "concepto_indeterminado_sin_hipotesis": {
        "codigo": "V18",
        "titulo": "Concepto jurídico indeterminado sin hipótesis",
        "nivel": "warning",
        "tags": ["concepto-indeterminado", "hipotesis", "interpretacion"],
        "help": "El texto contiene un concepto jurídico indeterminado (adecuado, razonable, peligro, "
                "suficiente, etc.) pero no hay `hipotesis` que fije su interpretación.",
        "help_uri": "https://docs.z3-normas_trafico.org/linter#concepto-indeterminado",
    },
    "falta_descripcion": {
        "codigo": "V19",
        "titulo": "Falta descripción",
        "nivel": "warning",
        "tags": ["descripcion", "documentacion"],
        "help": "Las disposiciones con modalidad deóntica deben tener un campo `descripcion` con una "
                "línea explicativa.",
        "help_uri": "https://docs.z3-normas_trafico.org/linter#falta-descripcion",
    },
    "falta_supuesto": {
        "codigo": "V20",
        "titulo": "Falta supuesto",
        "nivel": "error",
        "tags": ["supuesto", "obligatorio"],
        "help": "Una disposición con modalidad deóntica debe tener un `supuesto` (use "
                "`{pred: tautologia, args: []}` si es incondicional).",
        "help_uri": "https://docs.z3-normas_trafico.org/linter#falta-supuesto",
    },
    "consecuencia_mal_formada": {
        "codigo": "V21",
        "titulo": "Consecuencia mal formada",
        "nivel": "error",
        "tags": ["consecuencia", "estructura"],
        "help": "La consecuencia debe ser un mapa con exactamente una de `accion` o `estado`.",
        "help_uri": "https://docs.z3-normas_trafico.org/linter#consecuencia-mal-formada",
    },
    "texto_relegado_hipotesis": {
        "codigo": "V22",
        "titulo": "Texto relegado a hipótesis",
        "nivel": "warning",
        "tags": ["hipotesis", "texto-legal", "no-formalizado"],
        "help": "Parte del texto legal se relegó a `hipotesis` con frases como 'se modela como nota' o "
                "'no se formaliza'. Formalícelo en otra disposición o en `excepciones`.",
        "help_uri": "https://docs.z3-normas_trafico.org/linter#texto-relegado-hipotesis",
    },
    "hipotesis_duplicada": {
        "codigo": "V23",
        "titulo": "Hipótesis duplicada (copia y pega)",
        "nivel": "warning",
        "tags": ["hipotesis", "duplicado", "copia-pega"],
        "help": "La misma hipótesis aparece en múltiples disposiciones. Revise si es realmente la "
                "misma o si debe diferenciarse.",
        "help_uri": "https://docs.z3-normas_trafico.org/linter#hipotesis-duplicada",
    },
    "unidades_sin_formalizar": {
        "codigo": "V24",
        "titulo": "Unidades sin formalizar",
        "nivel": "warning",
        "tags": ["cobertura", "pendiente"],
        "help": "Hay unidades del corpus fuente que aún no tienen un archivo de formalización en "
                "`corpus/rgc/formalizacion/`.",
        "help_uri": "https://docs.z3-normas_trafico.org/linter#unidades-sin-formalizar",
    },
    "estructura_invalida": {
        "codigo": "V25",
        "titulo": "Estructura inválida",
        "nivel": "error",
        "tags": ["estructura", "yaml"],
        "help": "El archivo no tiene la estructura esperada: debe contener `unidad` y `disposiciones`.",
        "help_uri": "https://docs.z3-normas_trafico.org/linter#estructura-invalida",
    },
    "termino_no_valido": {
        "codigo": "V26",
        "titulo": "Término no válido",
        "nivel": "error",
        "tags": ["termino", "variable", "constante"],
        "help": "Un argumento no es una variable declarada ni una constante de enum válida.",
        "help_uri": "https://docs.z3-normas_trafico.org/linter#termino-no-valido",
    },
    "variable_sort_incorrecto": {
        "codigo": "V27",
        "titulo": "Variable con sort incorrecto",
        "nivel": "error",
        "tags": ["variable", "sort", "tipo"],
        "help": "La variable se declaró con un sort pero se usa en una posición que espera otro sort.",
        "help_uri": "https://docs.z3-normas_trafico.org/linter#variable-sort-incorrecto",
    },
    "variable_en_posicion_enum": {
        "codigo": "V28",
        "titulo": "Variable en posición de enum",
        "nivel": "error",
        "tags": ["variable", "enum", "constante"],
        "help": "Una variable se usa donde se espera un valor constante de enum.",
        "help_uri": "https://docs.z3-normas_trafico.org/linter#variable-en-posicion-enum",
    },
}


def _clasificar_mensaje(mensaje: str) -> tuple[str, str, str | None, list[str]]:
    """Clasifica un mensaje de lint en (categoria_codigo, subcategoria, valor_simbolo, tags_extra).
    
    Devuelve el código de categoría, una subcategoría específica, el valor del símbolo involucrado (si aplica),
    y tags adicionales.
    """
    # Quitar contexto de ruta tipo "art-XX/ap-YY/..."
    cuerpo = mensaje
    if ": " in cuerpo:
        posible_ctx, cuerpo = cuerpo.split(": ", 1)
        if "/" in posible_ctx:
            cuerpo = cuerpo.strip()

    # Primero, intentar extraer el código VXX del mensaje si está presente
    m_vxx = re.search(r"\[(V\d{2})\]", mensaje)
    vxx_codigo = m_vxx.group(1) if m_vxx else None

    # Mapear patrones a categorías
    mapeo = [
        (r"variable '([^']+)' declarada y no usada", "variable_no_usada", r"'([^']+)'"),
        (r"predicado '([^']+)' no está en el vocabulario", "predicado_no_en_vocabulario", r"'([^']+)'"),
        (r"acción '([^']+)' no está en el vocabulario", "accion_no_en_vocabulario", r"'([^']+)'"),
        (r"valor '([^']+)' no pertenece al enum", "valor_enum_invalido", r"'([^']+)'"),
        (r"función numérica '([^']+)' no está en el vocabulario", "funcion_no_en_vocabulario", r"'([^']+)'"),
        (r"modalidad '([^']+)' no válida", "modalidad_invalida", r"'([^']+)'"),
        (r"modalidad '([^']+)' exige tipo_contenido", "modalidad_sin_tipo_contenido", r"'([^']+)'"),
        (r"modalidad '([^']+)' no lleva 'consecuencia'", "modalidad_sin_consecuencia", r"'([^']+)'"),
        (r"modalidad '([^']+)' incompatible con consecuencia", "modalidad_incompatible_consecuencia", r"'([^']+)'"),
        (r"la fórmula necesita exactamente un operador", "formula_sin_operador", None),
        (r"clave desconocida '([^']+)'", "clave_desconocida", r"'([^']+)'"),
        (r"id duplicado", "id_duplicado", None),
        (r"id: solo \[a-z0-9-\]", "id_formato_invalido", None),
        (r"'parrafos' debe ser lista", "parrafos_formato_invalido", None),
        (r"párrafos sin cubrir", "parrafos_sin_cubrir", None),
        (r"el texto contiene 'salvo/excepto…' pero no hay 'excepciones'", "salvo_excepto_sin_excepciones", None),
        (r"el texto contiene magnitudes numéricas pero la formalización no usa 'cmp'", "magnitud_sin_cmp", None),
        (r"concepto jurídico indeterminado sin 'hipotesis'", "concepto_indeterminado_sin_hipotesis", None),
        (r"falta 'descripcion'", "falta_descripcion", None),
        (r"falta 'supuesto'", "falta_supuesto", None),
        (r"consecuencia necesita exactamente una de 'accion' o 'estado'", "consecuencia_mal_formada", None),
        (r"parte del texto relegada a 'hipotesis'", "texto_relegado_hipotesis", None),
        (r"la misma hipótesis aparece", "hipotesis_duplicada", None),
        (r"unidades sin formalizar", "unidades_sin_formalizar", None),
        (r"estructura inválida", "estructura_invalida", None),
        (r"término '([^']+)' no es variable declarada ni constante de enum", "termino_no_valido", r"'([^']+)'"),
        (r"variable '([^']+)' es ([^ ]+) pero se pide", "variable_sort_incorrecto", r"'([^']+)'"),
        (r"variable '([^']+)' en posición de enumeración", "variable_en_posicion_enum", r"'([^']+)'"),
    ]
    for patron, categoria, patron_valor in mapeo:
        mm = re.search(patron, cuerpo, re.I)
        if mm:
            valor_simbolo = None
            if patron_valor:
                mv = re.search(patron_valor, cuerpo)
                if mv:
                    valor_simbolo = mv.group(1)
            return categoria, "", valor_simbolo, []

    # Si no coincidió con ningún patrón específico pero hay un código VXX en el mensaje,
    # usar ese código como categoría
    if vxx_codigo:
        # Mapear códigos VXX conocidos a nombres de categoría
        mapeo_vxx = {
            "V01": "variable_no_usada",
            "V02": "predicado_no_en_vocabulario",
            "V03": "accion_no_en_vocabulario",
            "V04": "valor_enum_invalido",
            "V05": "funcion_no_en_vocabulario",
            "V06": "modalidad_invalida",
            "V07": "valor_enum_invalido",  # V07 en vocab_lint es "valor de enum"
            "V08": "variable_en_posicion_enum",
            "V09": "clave_desconocida",
            "V10": "clave_desconocida",
            "V11": "termino_no_valido",
            "V12": "id_duplicado",
            "V13": "id_formato_invalido",
            "V14": "clave_desconocida",
            "V15": "parrafos_sin_cubrir",
            "V16": "salvo_excepto_sin_excepciones",
            "V17": "magnitud_sin_cmp",
            "V18": "concepto_indeterminado_sin_hipotesis",
        }
        categoria = mapeo_vxx.get(vxx_codigo, "desconocido")
        return categoria, "", valor_simbolo, []

    return "desconocido", "", None, []


def _extraer_regla(mensaje: str, archivo_rel: str | None = None) -> dict:
    """Extrae información completa de una regla SARIF a partir de un mensaje de lint.
    
    Devuelve un diccionario con:
        rule_id: identificador único de la regla (ej. V01-art-10-ap3-variable_no_usada-c)
        titulo: título corto y descriptivo
        descripcion: mensaje completo del problema
        categoria: código de categoría (ej. variable_no_usada)
        nivel: severity (error/warning)
        tags: lista de tags para filtrado
        ayuda: texto de ayuda para resolver el problema
        ayuda_uri: URI de documentación
        valor_simbolo: símbolo involucrado (variable, predicado, etc.) o None
        archivo: archivo donde ocurre el problema
    """
    # Clasificar el mensaje
    categoria, subcategoria, valor_simbolo, tags_extra = _clasificar_mensaje(mensaje)
    cat_info = CATEGORIAS_PROBLEMA.get(categoria, {
        "codigo": "V99",
        "titulo": "Problema desconocido",
        "nivel": "warning",
        "tags": ["desconocido"],
        "help": mensaje,
        "help_uri": None,
    })

    # Construir rule_id: VXX-categoria[-archivo][-disposicion][-campo][-valor]
    rule_id_parts = [cat_info["codigo"]]

    # Determinar el contexto del archivo para el rule_id
    archivo_base = None
    id_disposicion = None
    campo_ctx = None

    if archivo_rel:
        archivo_base = archivo_rel.replace("\\", "/")
        # Si es un archivo de formalización de artículo, extraer disposición y campo del mensaje
        if archivo_base.startswith("corpus/rgc/formalizacion/"):
            cuerpo = mensaje
            if ": " in cuerpo:
                posible_ctx, _ = cuerpo.split(": ", 1)
                if "/" in posible_ctx:
                    partes = posible_ctx.split("/")
                    if len(partes) >= 2:
                        id_disposicion = partes[1]
                    if len(partes) >= 3:
                        campo_ctx = partes[2]
        elif archivo_rel.startswith("vocabulario/extensiones/"):
            # Archivo de extensión: usar el nombre del archivo sin .yaml
            nombre_ext = archivo_rel.replace("vocabulario/extensiones/", "").replace(".yaml", "")
            rule_id_parts.append(f"ext-{nombre_ext}")
        elif archivo_rel == "vocabulario/rgc.yaml":
            rule_id_parts.append("vocabulario-nucleo")

    if id_disposicion:
        rule_id_parts.append(id_disposicion)
    if campo_ctx:
        rule_id_parts.append(campo_ctx)
    rule_id_parts.append(categoria)
    if valor_simbolo:
        rule_id_parts.append(valor_simbolo.replace("'", ""))

    rule_id = "-".join(rule_id_parts)

    # Título: incluir categoría, símbolo si aplica, y contexto breve
    titulo_base = cat_info["titulo"]
    if valor_simbolo:
        titulo = f"{titulo_base}: {valor_simbolo}"
    else:
        titulo = titulo_base

    # Descripción: mensaje completo
    descripcion = mensaje

    # Nivel de severidad
    nivel = cat_info["nivel"]

    # Tags: categoría + tags extra
    tags = list(cat_info["tags"]) + tags_extra

    return {
        "rule_id": rule_id,
        "titulo": titulo,
        "descripcion": descripcion,
        "categoria": categoria,
        "nivel": nivel,
        "tags": tags,
        "ayuda": cat_info["help"],
        "ayuda_uri": cat_info["help_uri"],
        "valor_simbolo": valor_simbolo,
        "archivo": archivo_rel,
    }





def _buscar_bloque_disposicion(ruta_archivo: str, id_disposicion: str, campo: str | None = None) -> tuple[int, int]:
    """Busca el bloque de una disposición dentro de un archivo YAML formalizado.
    
    Devuelve (start_line, end_line) del bloque de la disposición.
    Si se especifica campo, intenta acotar el rango a partir de la línea de ese campo.
    """
    try:
        with open(ruta_archivo, encoding="utf-8") as f:
            lineas = f.readlines()
    except (OSError, UnicodeDecodeError):
        return (1, 1)

    # Buscar la línea donde está definida la disposición: "- id: XXX"
    patron_id = re.compile(rf"^\s*-\s+id:\s*{re.escape(id_disposicion)}\s*$")
    inicio = None
    indent_id = ""
    for i, linea in enumerate(lineas, 1):
        if patron_id.match(linea):
            inicio = i
            indent_id = lineas[i - 1][: len(lineas[i - 1]) - len(lineas[i - 1].lstrip())]
            break

    if inicio is None:
        return (1, 1)

    # Determinar el final del bloque: siguiente elemento de lista del mismo nivel
    fin = len(lineas)
    for j in range(inicio, len(lineas)):
        if j + 1 == inicio:
            continue
        linea = lineas[j]
        # Si llegamos a otro "- id:" del mismo nivel de indentación, el bloque termina antes
        if re.match(rf"^{re.escape(indent_id)}-\s+id:\s", linea):
            fin = j - 1
            break

    # Si se pide campo, buscar su línea dentro del bloque para acotar el inicio
    start_line = inicio
    if campo:
        for j in range(inicio - 1, fin):
            linea = lineas[j]
            if re.match(rf"^\s+{re.escape(campo)}:\s", linea):
                start_line = j + 1
                break

    return (start_line, fin)


def _buscar_linea_en_archivo(ruta_archivo: str, texto_buscar: str) -> int:
    """Busca en un archivo la primera línea que contiene el texto dado."""
    try:
        with open(ruta_archivo, encoding="utf-8") as f:
            for i, linea in enumerate(f, 1):
                if texto_buscar in linea:
                    return i
    except (OSError, UnicodeDecodeError):
        # Archivo ilegible: el SARIF apuntará a la línea 1 por defecto.
        return 1
    return 1


def _extraer_texto_busqueda(mensaje: str) -> tuple[str, str, str | None] | None:
    """Extrae (ruta_archivo, id_disposicion, campo) para encontrar la línea en el archivo.
    
    Devuelve None si no se puede determinar.
    
    Soporta dos formatos:
      1. [VXX] nombre_simbolo (archivo.yaml): mensaje  -> buscar en ese archivo
      2. art-XX/ap-YY/contexto: mensaje              -> buscar en corpus/rgc/formalizacion/art-XX.yaml
    """
    # Caso 1: [VXX] nombre_simbolo (archivo): mensaje
    # El archivo puede estar entre paréntesis después del nombre del símbolo
    m = re.search(r"\[(V\d{2})\].*?['\"]([^'\"]+)['\"]\s*\(([^)]+\.yaml)\)", mensaje)
    if m:
        nombre_simbolo = m.group(2)
        archivo = m.group(3)
        # Determinar si es un archivo de vocabulario o de extensión
        if archivo.startswith("vocabulario/"):
            ruta_real = archivo
        elif archivo.startswith("lote-"):
            ruta_real = f"vocabulario/extensiones/{archivo}"
        else:
            ruta_real = archivo
        return (ruta_real, nombre_simbolo, None)

    # Caso 1b: [VXX] nombre_simbolo (archivo): mensaje  (sin .yaml, asumir extensión)
    m = re.search(r"\[(V\d{2})\].*?['\"]([^'\"]+)['\"]\s*\(([^)]+)\)", mensaje)
    if m:
        nombre_simbolo = m.group(2)
        archivo = m.group(3)
        if archivo.startswith("lote-"):
            ruta_real = f"vocabulario/extensiones/{archivo}.yaml"
        else:
            ruta_real = archivo if archivo.endswith(".yaml") else f"{archivo}.yaml"
        return (ruta_real, nombre_simbolo, None)

    # Caso 2: art-XX/ap-YY/contexto: mensaje -> buscar id: ap-YY en el archivo YAML
    m = re.match(r"art-\d+/(\S+?)(?:/supuesto|/estado|/accion|/exc|\s*:)", mensaje)
    if m:
        id_disposicion = m.group(1)
        m2 = re.match(r"art-\d+/\S+?(/[^/]+)", mensaje)
        campo = None
        if m2:
            campo_raw = m2.group(1)
            campo = campo_raw.strip("/").split("/")[0]
        m3 = re.match(r"(art-\d+)", mensaje)
        if m3:
            articulo = m3.group(1)
            return (f"corpus/rgc/formalizacion/{articulo}.yaml", id_disposicion, campo)

    return None


def _exportar_sarif(resultados: list[dict], ruta_sarif: Path) -> None:
    import json

    reglas_vistas: dict[str, dict] = {}
    sarif_results = []
    for r in resultados:
        mensaje = r["mensaje"]
        archivo_rel = r.get("archivo")
        info = _extraer_regla(mensaje, archivo_rel)
        rule_id = info["rule_id"]
        regla = {
            "id": rule_id,
            "shortDescription": {"text": info["titulo"]},
            "fullDescription": {"text": info["descripcion"]},
            "help": {"text": info["ayuda"]},
            "properties": {
                "tags": info["tags"],
                "category": info["categoria"],
                "precision": "very high",
                "problem.severity": info["nivel"],
                "valueSymbol": info["valor_simbolo"] or "",
            },
        }
        if info["ayuda_uri"]:
            regla["helpUri"] = info["ayuda_uri"]
        reglas_vistas[rule_id] = regla

        # Construir location con rango de líneas preciso
        location = None
        if archivo_rel:
            archivo = archivo_rel.replace("\\", "/")
            start_line = 1
            end_line = 1
            busqueda = _extraer_texto_busqueda(mensaje)
            if busqueda:
                ruta_buscar, id_disposicion, campo = busqueda
                if ruta_buscar == "vocabulario/rgc.yaml":
                    ruta_real = "vocabulario/rgc.yaml"
                    texto_simbolo = f"'{id_disposicion}'"
                    linea = _buscar_linea_en_archivo(ruta_real, texto_simbolo)
                    start_line = end_line = linea
                else:
                    start_line, end_line = _buscar_bloque_disposicion(archivo, id_disposicion, campo)
            location = {
                "physicalLocation": {
                    "artifactLocation": {"uri": archivo},
                    "region": {
                        "startLine": start_line,
                        "endLine": end_line,
                    },
                }
            }

        resultado_sarif = {
            "ruleId": rule_id,
            "level": info["nivel"],
            "message": {"text": info["descripcion"]},
            "properties": {
                "categoria": info["categoria"],
                "valorSimbolo": info["valor_simbolo"] or "",
                "tags": info["tags"],
            },
        }
        if location:
            resultado_sarif["locations"] = [location]
        sarif_results.append(resultado_sarif)

    # Ordenar reglas por rule_id para salida determinística
    reglas_ordenadas = sorted(reglas_vistas.values(), key=lambda r: r["id"])

    sarif = {
        "$schema": "https://raw.githubusercontent.com/oasis-tcs/sarif-spec/master/Schemata/sarif-schema-2.1.0.json",
        "version": "2.1.0",
        "runs": [{
            "tool": {
                "driver": {
                    "name": "Vocab & Formalizations Linter",
                    "semanticVersion": "2.0.0",
                    "rules": reglas_ordenadas,
                }
            },
            "results": sarif_results,
        }]
    }
    ruta_sarif.write_text(json.dumps(sarif, indent=2, ensure_ascii=False), encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    import argparse

    ap = argparse.ArgumentParser(description="Lint de formalizaciones compactas del RGC")
    ap.add_argument("archivos", nargs="*", help="YAML a revisar (por defecto, todos)")
    ap.add_argument("--raiz", default=".")
    ap.add_argument("--solo-errores", action="store_true")
    ap.add_argument("--resumen", action="store_true")
    ap.add_argument("--sarif", help="Ruta para exportar los resultados en formato SARIF")
    a = ap.parse_args(argv)
    raiz = Path(a.raiz)
    v = cargar_vocab(raiz)
    unidades = cargar_unidades(raiz / "corpus/rgc/fuente/unidades.json")
    err = list(v.errores)
    avi = list(v.avisos)
    archivos = [Path(x) for x in a.archivos] or sorted((raiz / "corpus/rgc/formalizacion").glob("*.yaml"))
    resultados_sarif: list[dict] = []
    for f in archivos:
        try:
            r = lint_archivo(v, unidades, f)
        except Exception as exc:  # un archivo mal formado no debe tumbar el lint de los demás
            r = Informe()
            r.e(f.name, f"[L00] estructura inválida; el linter no pudo analizarlo ({type(exc).__name__}: {exc})")
        err += r.errores
        avi += r.avisos
        archivo_rel = str(f).replace("\\", "/")
        for m in r.errores:
            resultados_sarif.append({"archivo": archivo_rel, "mensaje": m, "nivel": "error"})
        for m in r.avisos:
            resultados_sarif.append({"archivo": archivo_rel, "mensaje": m, "nivel": "warning"})
    pend = set(unidades) - {f.stem for f in (raiz / "corpus/rgc/formalizacion").glob("*.yaml")}
    if not a.archivos and pend:
        avi.append(f"unidades sin formalizar: {len(pend)}")
        resultados_sarif.append({"archivo": "corpus/rgc/fuente/unidades.json", "mensaje": avi[-1], "nivel": "warning"})
    if a.sarif:
        _exportar_sarif(resultados_sarif, Path(a.sarif))
    if not a.resumen:
        for m in err:
            print("ERROR", m)
        if not a.solo_errores:
            for m in avi:
                print("AVISO", m)
    print(f"{len(archivos)} archivos · {len(err)} errores · {len(avi)} avisos")
    return 1 if err else 0


if __name__ == "__main__":
    sys.exit(main())
