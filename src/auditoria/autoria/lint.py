"""Linter de formalizaciones compactas (corpus/rgc/formalizacion/*.yaml)."""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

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


def _extraer_regla(mensaje: str) -> tuple[str, str, str]:
    """Extrae (rule_id, titulo, descripcion) de un mensaje de lint."""
    # Buscar código de regla tipo [VXX]
    m = re.search(r"\[(V\d{2})\]", mensaje)
    if m:
        rule_id = m.group(1)
        resto = mensaje[m.end():].strip()
        if "] " in resto:
            resto = resto.split("] ", 1)[1]
    else:
        # Sin código VXX: usar contexto del mensaje como identificador de regla
        rule_id = "V00"
        resto = mensaje

    # Limpiar el contexto de ruta (ej. "art-21/ap2-b/supuesto/conduce: ...")
    # Quitar la parte antes del primer ": " si parece un camino/contexto
    if ": " in resto:
        posible_contexto, resto = resto.split(": ", 1)
        # Si el contexto parece un path (contiene / o .yaml), usarlo para el rule_id
        if "/" in posible_contexto or posible_contexto.endswith(".yaml"):
            partes_contexto = posible_contexto.split("/")
            rule_id = f"{rule_id}-{partes_contexto[0]}" if rule_id == "V00" else rule_id

    # Título: usar el mensaje completo para que sea descriptivo
    titulo = mensaje

    # Descripción: el mensaje completo
    descripcion = mensaje

    # Si el título es muy largo, acortar
    if len(titulo) > 100:
        titulo = titulo[:97] + "..."

    return rule_id, titulo, descripcion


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
    """
    # Caso: [VXX] nombre_simbolo (archivo): mensaje -> buscar en vocabulario/rgc.yaml
    m = re.search(r"\[(V\d{2})\].*?['\"]([^'\"]+)['\"]", mensaje)
    if m:
        nombre_simbolo = m.group(2)
        return ("vocabulario/rgc.yaml", nombre_simbolo, None)

    # Caso: art-XX/ap-YY/contexto: mensaje -> buscar id: ap-YY en el archivo YAML
    # El contexto puede ser: supuesto, estado, accion, exc, etc.
    m = re.match(r"art-\d+/(\S+?)(?:/supuesto|/estado|/accion|/exc|\s*:)", mensaje)
    if m:
        id_disposicion = m.group(1)
        # Extraer el campo del contexto (después del id, antes del siguiente /)
        m2 = re.match(r"art-\d+/\S+?(/[^/]+)", mensaje)
        campo = None
        if m2:
            campo_raw = m2.group(1)
            campo = campo_raw.strip("/").split("/")[0]
        # Extraer el número de artículo del mensaje para construir la ruta
        m3 = re.match(r"(art-\d+)", mensaje)
        if m3:
            articulo = m3.group(1)
            return (f"corpus/rgc/formalizacion/{articulo}.yaml", id_disposicion, campo)

    return None


def _exportar_sarif(resultados: list[dict], ruta_sarif: Path) -> None:
    import json

    reglas_vistas: dict[str, str] = {}
    sarif_results = []
    for r in resultados:
        nivel = r.get("nivel", "error")
        mensaje = r["mensaje"]
        rule_id, titulo, descripcion = _extraer_regla(mensaje)
        reglas_vistas.setdefault(rule_id, titulo)
        archivo = r["archivo"]
        if archivo is not None:
            archivo = archivo.replace("\\", "/")

        # Intentar encontrar el rango de líneas real en el archivo
        start_line = 1
        end_line = 1
        location = None
        if archivo:
            busqueda = _extraer_texto_busqueda(mensaje)
            if busqueda:
                ruta_buscar, id_disposicion, campo = busqueda
                # Si el mensaje especifica un archivo de vocabulario, usar ese; si no, usar el archivo del resultado
                if ruta_buscar == "vocabulario/rgc.yaml":
                    ruta_real = "vocabulario/rgc.yaml"
                    texto_simbolo = f"'{id_disposicion}'"
                    linea = _buscar_linea_en_archivo(ruta_real, texto_simbolo)
                    start_line = linea
                    end_line = linea
                else:
                    ruta_real = archivo
                    start_line, end_line = _buscar_bloque_disposicion(ruta_real, id_disposicion, campo)
            location = {
                "physicalLocation": {
                    "artifactLocation": {"uri": archivo},
                    "region": {
                        "startLine": start_line,
                        "endLine": end_line
                    }
                }
            }

        resultado_sarif = {
            "ruleId": rule_id,
            "level": nivel,
            "message": {"text": descripcion},
        }
        if location:
            resultado_sarif["locations"] = [location]
        sarif_results.append(resultado_sarif)
    sarif = {
        "$schema": "https://raw.githubusercontent.com/oasis-tcs/sarif-spec/master/Schemata/sarif-schema-2.1.0.json",
        "version": "2.1.0",
        "runs": [{
            "tool": {
                "driver": {
                    "name": "Vocab & Formalizations Linter",
                    "rules": [
                        {"id": rid, "shortDescription": {"text": desc}}
                        for rid, desc in reglas_vistas.items()
                    ]
                }
            },
            "results": sarif_results
        }]
    }
    ruta_sarif.write_text(json.dumps(sarif, indent=2), encoding="utf-8")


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
        resultados_sarif.append({"archivo": None, "mensaje": avi[-1], "nivel": "warning"})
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
