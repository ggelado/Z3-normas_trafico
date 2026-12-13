"""Lint semántico del vocabulario cerrado.

Las reglas V01-V17 codifican los fallos reales observados al dejar que varios agentes amplíen el
vocabulario por su cuenta (≈1000 predicados en 19 extensiones: compuestos con «o»/«y», valores de
enum disfrazados de predicado, umbrales en el nombre, familias `vehiculo_estacionado_*`, duplicados
casi idénticos, modalidad dentro del nombre…). Ver docs/guias/03-guia-revision-y-motores.md §Vocabulario.

Un símbolo puede silenciar reglas con  lint_ok: "V08 motivo"  (el motivo es obligatorio).
"""

from __future__ import annotations

import re
import unicodedata
from collections import Counter, defaultdict
from dataclasses import dataclass
from typing import Any

# ---------------------------------------------------------------------------------------------
# Catálogo de reglas: código -> (severidad, resumen). Se usa también para generar la documentación.
# ---------------------------------------------------------------------------------------------
REGLAS: dict[str, tuple[str, str]] = {
    "V01": ("E", "formato del nombre: snake_case ASCII, sin conectores lógicos, ≤5 palabras"),
    "V02": ("E", "negación (sintáctica o léxica) en el nombre: la negación va en `not` o en la modalidad"),
    "V03": ("E", "número o unidad en el nombre: usa función numérica + cmp"),
    "V04": ("E", "umbral o grado en el nombre (mínimo, superior, excede…): usa función numérica + cmp"),
    "V05": ("E", "modalidad deóntica en el nombre (debe, puede, obligatorio, permitido…)"),
    "V06": ("E", "el nombre es una lista de sustantivos o no empieza por verbo: oculta una disyunción o un enum"),
    "V07": ("E", "valor de enum disfrazado de predicado: usa el predicado de clasificación + valor"),
    "V08": ("A", "el nombre repite el sort de su primer argumento (`vehiculo_…(Vehiculo)`)"),
    "V09": ("E", "familia de predicados con prefijo/sufijo común y misma firma: debe ser un enum"),
    "V10": ("E", "casi-duplicado de otro símbolo con la misma firma"),
    "V11": ("E", "la definición contiene conectores (y, o, ni, coma-lista): no es un átomo"),
    "V12": ("E", "la definición es condicional (si, cuando, salvo, aunque, mientras…)"),
    "V13": ("E", "la definición expresa una negación: define el hecho positivo"),
    "V14": ("E", "definición vacía, demasiado corta o que solo repite el nombre"),
    "V15": ("A", "aridad excesiva (>3 argumentos); >4 es error"),
    "V16": ("E", "símbolo de extensión sin uso en el corpus (o usado una sola vez: aviso)"),
    "V17": ("A", "extensión demasiado grande: señal de que no se consultó el núcleo"),
    "V19": ("A", "especialización no declarada: el nombre amplía el de un símbolo general sin subsunción/alias"),
    "V20": ("A", "símbolo usado en un solo artículo: señal de que es demasiado específico (¿cmp, enum, o el general?)"),
    "V21": ("E", "el mismo concepto con distinto símbolo (sinónimo/duplicado) sin alias ni subsunción"),
    "V18": ("E", "subsunción inválida: referencia inexistente, variable no ligada o justificación ausente"),
}

NUM_PALABRAS = {"dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve", "diez", "veinte", "treinta",
                "cien", "ciento", "mil"}
UNIDADES = {"anos", "anios", "ano", "metros", "metro", "km", "kmh", "horas", "hora", "minutos", "minuto",
            "segundos", "kilos", "kg", "toneladas", "litros", "grados", "gramos", "dias", "porciento", "centimetros"}
UMBRALES = {"minimo", "minima", "maximo", "maxima", "inferior", "superior", "mayor", "menor", "exceso",
            "excesivo", "excesiva", "excede", "supera", "sobrepasa", "alcanza", "elevado", "elevada", "alto",
            "alta", "bajo", "baja", "reducido", "reducida", "limite", "limites", "umbral"}
NEGACION_LEXICA = {"sin", "no", "ni", "carece", "carecen", "carencia", "falta", "faltan", "ausencia",
                   "ausente", "inexistente", "imposible", "inadecuado", "inadecuada", "indebido", "indebida",
                   "indebidos", "incorrecto", "incorrecta", "ilegal", "incompleto", "incompleta", "inhabilitado",
                   "desactivado", "deshabilitado", "desabrochado", "nunca", "ningun", "ninguna", "incompatible",
                   "injustificado", "injustificada", "innecesario", "innecesaria"}
MODAL_ERROR = {"debe", "deben", "puede", "pueden", "podra", "procede", "obligatorio", "obligatoria", "obligado",
               "obligada", "prohibido", "prohibida", "permitido", "permitida", "exigible", "exigido", "exigida",
               "aconseja", "aconsejan", "exige", "exigen", "requiere", "requieren"}
MODAL_AVISO = {"permite", "permiten", "necesario", "necesaria"}
STOP = {"el", "la", "los", "las", "de", "del", "en", "a", "al", "por", "con", "para", "un", "una", "unos", "unas",
        "que", "se", "su", "sus", "lo", "como", "es", "esta", "son", "estan", "otro", "otra", "otros", "otras"}
GENERICAS = {"es", "esta", "tiene", "hay", "lleva", "tienen", "son", "estan", "ha", "han"}
PREFIJOS_NEUTROS = GENERICAS | {"de", "en", "por", "a", "un", "una", "el", "la", "para", "con", "tipo", "clase"}
# Verbos/prefijos aceptados como primer término de un predicado de estado.
INICIOS_BASE = {"es", "esta", "tiene", "hay", "lleva", "usa", "circula", "conduce", "ha", "se", "existe", "cumple",
                "presta", "presenta", "realiza", "ocupa", "invade", "excede", "supera", "emite", "transporta",
                "muestra", "senala", "afecta", "causa", "forma", "arrastra", "adelanta", "entorpece", "deslumbra",
                "obstruye", "prevalece", "sobresale", "oculta", "disminuye", "permite", "intenta", "fuerza",
                "quedara", "ejerce", "agente", "semaforo", "tautologia", "trayectorias", "puede"}

CONECTORES_NOMBRE = ("_y_", "_o_", "_si_", "_cuando_", "_salvo_", "_siempre_", "_aunque_", "_mientras_", "_ni_",
                     "_e_", "_u_", "_pero_", "_excepto_")
RE_COND = re.compile(r"\b(si|cuando|salvo|excepto|aunque|mientras|siempre que|a menos que|siempre y cuando|"
                     r"en caso de que|en el caso de que)\b")
RE_CONECT = re.compile(r"\b(y|o|ni|e|u|asi como|ademas|tambien|asimismo|y/o)\b")
RE_NEG_DEF = re.compile(r"^(no|sin)\b|\b(no es|no hay|no tiene|no existe|no se|carece|carecen|ausencia de|falta de|"
                        r"sin que|sin|imposible|ningun[oa]?)\b")


def _sin_acentos(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def _norm_def(d: str) -> str:
    """Definición sin paréntesis ni código (lo que va entre () o `` son ejemplos/notas) y sin acentos."""
    d = re.sub(r"\([^)]*\)", " ", d)
    d = re.sub(r"`[^`]*`", " ", d)
    return _sin_acentos(d.lower())


def _snake(sort: str) -> str:
    return re.sub(r"(?<!^)(?=[A-Z])", "_", sort).lower()


def _stem(tok: str) -> str:
    t = _sin_acentos(tok.lower())
    for suf in ("es", "s"):
        if len(t) > 4 and t.endswith(suf):
            return t[: -len(suf)]
    return t


def _tokens(nombre: str) -> list[str]:
    return nombre.split("_")


@dataclass
class Hallazgo:
    regla: str
    sev: str  # "E" | "A"
    tipo: str
    nombre: str
    origen: str
    msg: str

    def texto(self) -> str:
        return f"[{self.regla}] {self.tipo} '{self.nombre}' ({self.origen}): {self.msg}"


def _silenciadas(spec: dict[str, Any]) -> set[str]:
    ok = spec.get("lint_ok")
    if not ok:
        return set()
    return set(re.findall(r"V\d{2}", str(ok)))


def _valores_enum(v: Any) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for e, val in v.enums.items():
        if isinstance(val, dict):
            if "valores" in val:
                out[e] = list(val["valores"])
        else:
            out[e] = list(val)
    return out


SINONIMOS = [{"obstaculiza", "entorpece", "dificulta", "estorba"}, {"circula", "transita"},
             {"dispone", "posee", "tiene"}, {"vehiculo", "automovil_generico"}, {"peligro", "riesgo"},
             {"detiene", "inmoviliza"}, {"lugar", "zona"}, {"autoriza", "habilita", "permite_circular"},
             {"anchura", "ancho"}, {"longitud", "largo"}]
MIN_ARTICULOS = 8  # V20 solo tiene sentido cuando ya hay corpus suficiente


def _canon(tok: str) -> str:
    for g in SINONIMOS:
        if tok in g:
            return sorted(g)[0]
    return tok


def analizar(v: Any, origen: dict[tuple[str, str], str] | None = None,
             uso: Counter[str] | None = None,
             uso_art: dict[str, set[str]] | None = None) -> list[Hallazgo]:
    """Analiza el vocabulario efectivo. `origen[(cat, nombre)]` = archivo; `uso` = apariciones en el corpus."""
    origen = origen or {}
    hall: list[Hallazgo] = []
    enums = _valores_enum(v)
    inicios_nucleo = set(INICIOS_BASE)
    subs = list(getattr(v, "subsunciones", []) or [])
    particulares = {d["particular"]["pred"] for d in subs
                    if d.get("tipo") == "predicado" and isinstance(d.get("particular"), dict)}
    decl: set[tuple[str, str]] = {(d["particular"]["pred"], d["general"]["pred"]) for d in subs
                                  if d.get("tipo") == "predicado" and isinstance(d.get("particular"), dict)
                                  and isinstance(d.get("general"), dict)}
    for k, val in getattr(v, "alias", {}).items():
        decl.add((k, val))
        decl.add((val, k))
    cierre = set(decl)
    cambio = True
    while cambio:
        cambio = False
        for (a, b) in list(cierre):
            for (c, d) in list(cierre):
                if b == c and (a, d) not in cierre:
                    cierre.add((a, d))
                    cambio = True
    for n in v.predicados:
        if origen.get(("predicados", n), "rgc.yaml") == "rgc.yaml":
            inicios_nucleo.add(_tokens(n)[0])

    def add(regla: str, tipo: str, nombre: str, msg: str, sev: str | None = None) -> None:
        spec = getattr(v, {"predicado": "predicados", "accion": "acciones", "funcion": "funciones"}[tipo])[nombre]
        if regla in _silenciadas(spec):
            return
        clave = ({"predicado": "predicados", "accion": "acciones", "funcion": "funciones"}[tipo], nombre)
        hall.append(Hallazgo(regla, sev or REGLAS[regla][0], tipo, nombre, origen.get(clave, "rgc.yaml"), msg))

    # -- reglas por símbolo -----------------------------------------------------------------
    for tipo, cat in (("predicado", v.predicados), ("accion", v.acciones), ("funcion", v.funciones)):
        for nombre, spec in cat.items():
            toks = _tokens(nombre)
            toks_n = [_sin_acentos(t) for t in toks]
            if not re.match(r"^[a-z][a-z0-9_]*$", nombre):
                add("V01", tipo, nombre, "solo [a-z0-9_] ASCII y empieza por letra")
            if any(c in nombre + "_" for c in CONECTORES_NOMBRE):
                add("V01", tipo, nombre, "contiene conector lógico; descompón en átomos")
            if len(toks) > 5:
                add("V01", tipo, nombre, f"{len(toks)} palabras (máx. 5): probablemente no es atómico")
            if nombre.startswith("no_") or "_no_" in nombre or nombre.startswith("sin_") or "_sin_" in nombre:
                add("V02", tipo, nombre, "negación en el nombre; usa `not` (o la modalidad)")
            neg = sorted(set(toks_n) & NEGACION_LEXICA - {"no", "sin"})
            if neg:
                add("V02", tipo, nombre, f"negación léxica ({', '.join(neg)}): define el hecho positivo y usa `not`")
            if re.search(r"\d", nombre) or set(toks_n) & NUM_PALABRAS:
                add("V03", tipo, nombre, "número en el nombre; usa función numérica + cmp")
            uni = set(toks_n) & UNIDADES
            if uni and tipo != "funcion":
                add("V03", tipo, nombre, f"unidad en el nombre ({', '.join(sorted(uni))})")
            if tipo == "predicado":
                umb = sorted(set(toks_n) & UMBRALES)
                if umb:
                    add("V04", tipo, nombre, f"umbral/grado en el nombre ({', '.join(umb)}): ¿función numérica + cmp?")
                m_err = sorted(set(toks_n) & MODAL_ERROR)
                m_av = sorted(set(toks_n) & MODAL_AVISO)
                if m_err:
                    add("V05", tipo, nombre,
                        f"modalidad en el nombre ({', '.join(m_err)}): la deóntica va en `modalidad`")
                elif m_av:
                    add("V05", tipo, nombre, f"posible modalidad en el nombre ({', '.join(m_av)})", "A")
                if len(toks) >= 2 and toks_n[0] not in inicios_nucleo and toks_n[0] not in INICIOS_BASE:
                    add("V06", tipo, nombre, f"empieza por '{toks[0]}', que no es un verbo/prefijo conocido: "
                        "los nombres tipo `sustantivo_sustantivo` esconden una disyunción o un enum")
                # sort redundante
                if spec.get("args"):
                    s0 = spec["args"][0]
                    chain: list[str] = []
                    cur: str | None = s0
                    while cur and cur in v.sorts:
                        chain.append(cur)
                        cur = v.sorts[cur]
                    for s in chain[:2]:
                        if nombre.startswith(_snake(s) + "_"):
                            add("V08", tipo, nombre, f"repite el sort del primer argumento ({s}); quítalo del nombre")
                            break
                # valor de enum disfrazado
                resto = [t for t in toks_n]
                sorts_tok = {_snake(s) for s in v.sorts} | {"vehiculo", "via", "lugar", "conductor", "usuario",
                                                            "persona"}
                while resto and (resto[0] in PREFIJOS_NEUTROS or resto[0] in sorts_tok):
                    resto = resto[1:]
                while resto and (resto[-1] in PREFIJOS_NEUTROS or resto[-1] in sorts_tok):
                    resto = resto[:-1]
                clave = "_".join(resto)
                if clave and spec.get("args"):
                    for e, vals in enums.items():
                        if clave in {_sin_acentos(x) for x in vals}:
                            pred_cls = next((p for p, s in v.predicados.items()
                                             if len(s.get("args", [])) == 2 and s["args"][1] == e), None)
                            if pred_cls is not None:
                                c0 = v.predicados[pred_cls]["args"][0]
                                a0 = spec["args"][0]
                                if not (v.es_subsort(a0, c0) or v.es_subsort(c0, a0)):
                                    continue  # el enum clasifica otra cosa (p. ej. TipoSemaforo vs Lugar)
                            tip = (f"usa {pred_cls}(x, {clave})" if pred_cls
                                   else f"añade un predicado de clasificación sobre {e}")
                            if nombre in particulares:
                                break  # ya declarado como subsunción del clasificador general
                            add("V07", tipo, nombre, f"es el valor {e}.{clave}; {tip}")
                            break
                    else:
                        st = {_stem(t) for t in toks_n}
                        for e, vals in enums.items():
                            hit = next((x for x in vals if len(x.split("_")) >= 2 and
                                        {_stem(t) for t in _sin_acentos(x).split("_")} <= st), None)
                            if hit:
                                add("V07", tipo, nombre, f"contiene el valor de enum {e}.{hit}: "
                                    "¿es una clasificación?", "A")
                                break
            # -- definición --
            d = str(spec.get("def", "")).strip()
            dn = _norm_def(d)
            if len(d.split()) < 3 or _sin_acentos(d.lower()).replace(" ", "_") == nombre:
                add("V14", tipo, nombre, "definición vacía, muy corta o repite el nombre")
            if tipo == "predicado":
                if RE_COND.search(dn):
                    add("V12", tipo, nombre, f"definición condicional: «{d}»")
                if RE_CONECT.search(dn) or dn.count(",") >= 2:
                    add("V11", tipo, nombre, f"definición con conectores/lista: «{d}»; un predicado = un hecho "
                        "(separa en átomos, o usa un enum; ejemplos entre paréntesis no cuentan)")
                if RE_NEG_DEF.search(dn):
                    add("V13", tipo, nombre, f"la definición niega: «{d}»")
                if len(spec.get("args", [])) > 4:
                    add("V15", tipo, nombre, f"{len(spec['args'])} argumentos", "E")
                elif len(spec.get("args", [])) > 3:
                    add("V15", tipo, nombre, f"{len(spec['args'])} argumentos")
            elif RE_COND.search(dn):
                add("V12", tipo, nombre, f"definición condicional: «{d}»")

    # -- familias (prefijo/sufijo común con misma firma) ------------------------------------------
    grupos: dict[tuple, set[str]] = defaultdict(set)
    for n, spec in v.predicados.items():
        t = [_sin_acentos(x) for x in _tokens(n)]
        sig = tuple(spec.get("args", []))
        for k in range(2, len(t)):
            grupos[("pre", sig, tuple(t[:k]))].add(n)
        for k in range(2, len(t)):
            grupos[("suf", sig, tuple(t[-k:]))].add(n)
    avisados: set[frozenset[str]] = set()
    for (modo, _sig, parte), miembros in sorted(grupos.items(), key=lambda kv: -len(kv[0][2])):
        umbral = 4 if len(parte) == 2 else 3
        if len(miembros) < umbral or frozenset(miembros) in avisados:
            continue
        if modo == "suf" and set(parte) <= PREFIJOS_NEUTROS:
            continue
        if all(m in avisados_flat(avisados) for m in miembros):
            continue
        avisados.add(frozenset(miembros))
        for m in sorted(miembros):
            add("V09", "predicado", m, f"pertenece a una familia de {len(miembros)} predicados "
                f"con {'prefijo' if modo == 'pre' else 'sufijo'} `{'_'.join(parte)}` y misma firma "
                f"({', '.join(sorted(miembros)[:4])}…): crea un enum y un único predicado")

    # -- casi-duplicados ---------------------------------------------------------------------
    info: dict[str, tuple[tuple[str, ...], frozenset[str], frozenset[str], str]] = {}
    for n, spec in v.predicados.items():
        nom = frozenset(_canon(_stem(t)) for t in _tokens(n) if _sin_acentos(t) not in STOP | GENERICAS)
        dfn = frozenset(_stem(t) for t in re.findall(r"[a-z]+", _norm_def(str(spec.get("def", "")))) if
                        t not in STOP and len(t) > 2)
        defi = re.sub(r"\s+", " ", _norm_def(str(spec.get("def", "")))).strip()
        info[n] = (tuple(spec.get("args", [])), nom, dfn, defi)
    nombres = sorted(info)
    for i, a in enumerate(nombres):
        sa, na, da, ta = info[a]
        for b in nombres[i + 1:]:
            sb, nb, db, tb = info[b]
            if sa != sb or not na or not nb:
                continue
            jn = len(na & nb) / len(na | nb)
            jd = len(da & db) / len(da | db) if da and db else 0.0
            if ta == tb or jn >= 0.8 or (jd >= 0.75 and jn >= 0.4):
                add("V10", "predicado", b, f"casi duplicado de '{a}' (nombre {jn:.0%}, definición {jd:.0%}); "
                    "reutiliza uno o define un alias")

    # -- extensiones -------------------------------------------------------------------------
    por_ext: dict[str, list[str]] = defaultdict(list)
    for (cat, n), o in origen.items():
        if o != "rgc.yaml" and cat in ("predicados", "acciones", "funciones"):
            por_ext[o].append(n)
    for o, lst in por_ext.items():
        if len(lst) > 12:
            hall.append(Hallazgo("V17", "A", "extension", o, o,
                                 (f"[V17] extensión '{o}' con {len(lst)} símbolos (>12): "
                                  "revisa el catálogo antes de ampliar").replace("[V17] ", "")))
    if uso is not None:
        for (cat, n), o in origen.items():
            if o == "rgc.yaml" or cat not in ("predicados", "acciones", "funciones"):
                continue
            tipo = {"predicados": "predicado", "acciones": "accion", "funciones": "funcion"}[cat]
            if uso.get(n, 0) == 0:
                add("V16", tipo, n, "símbolo de extensión que ningún archivo usa: bórralo")
    # -- V20: símbolos usados en un solo artículo ---------------------------------------------
    if uso_art:
        total = set().union(*uso_art.values()) if uso_art else set()
        if len(total) >= MIN_ARTICULOS:
            for tipo, cat in (("predicado", v.predicados), ("accion", v.acciones), ("funcion", v.funciones)):
                for n in cat:
                    arts = uso_art.get(n, set())
                    if len(arts) == 1:
                        add("V20", tipo, n, f"solo lo usa {next(iter(arts))} (de {len(total)} artículos formalizados): "
                            "¿es demasiado específico? Reutiliza el general, un enum o cmp")
    # -- V19/V21: especializaciones sin declarar y sinónimos ------------------------------------
    TRIVIAL = STOP | GENERICAS | {"vehiculo", "via", "lugar", "zona", "conductor", "usuario", "persona"}

    def cont(n: str) -> frozenset[str]:
        return frozenset(_canon(_stem(t)) for t in _tokens(n) if _sin_acentos(t) not in TRIVIAL)

    nm = {n: cont(n) for n in v.predicados}
    for a in sorted(v.predicados):
        for b in sorted(v.predicados):
            if a >= b:
                continue
            sa, sb = v.predicados[a].get("args", []), v.predicados[b].get("args", [])
            if len(sa) != len(sb) or not nm[a] or not nm[b]:
                continue
            compat = all(x == y or v.es_subsort(x, y) or v.es_subsort(y, x)
                         for x, y in zip(sa, sb, strict=False))
            if not compat or (a, b) in cierre or (b, a) in cierre:
                continue
            if nm[a] == nm[b]:
                add("V21", "predicado", b, f"mismo concepto que '{a}' con otro nombre: unifícalos (alias) o "
                    "declara la subsunción")
            elif nm[a] < nm[b] and len(nm[a]) >= 1:
                add("V19", "predicado", b, f"parece una especialización de '{a}' (su nombre lo amplía): declara "
                    f"la subsunción {b} ⇒ {a} en `subsunciones` o fusiónalos",
                    "E" if origen.get(("predicados", b), "rgc.yaml") != "rgc.yaml" else "A")
            elif nm[b] < nm[a] and len(nm[b]) >= 1:
                add("V19", "predicado", a, f"parece una especialización de '{b}' (su nombre lo amplía): declara "
                    f"la subsunción {a} ⇒ {b} en `subsunciones` o fusiónalos",
                    "E" if origen.get(("predicados", a), "rgc.yaml") != "rgc.yaml" else "A")
    valores_decl = {(d.get("enum"), d.get("particular"), d.get("general")) for d in subs if d.get("tipo") == "valor"}
    for e, vals in enums.items():
        for x in vals:
            for y in vals:
                tx, ty = cont(x), cont(y)
                if x != y and ty and ty < tx and (e, x, y) not in valores_decl and \
                        e not in getattr(v, "lint_ok_enums", {}):
                    hall.append(Hallazgo("V19", "A", "enum", f"{e}.{x}", "rgc.yaml",
                                         f"especialización de '{y}' sin subsunción de tipo valor ({x} ⇒ {y}); "
                                         "decláralo en `subsunciones` o añade el enum a `lint_ok_enums` con motivo"))
    return hall


def avisados_flat(avisados: set[frozenset[str]]) -> set[str]:
    out: set[str] = set()
    for s in avisados:
        out |= s
    return out
