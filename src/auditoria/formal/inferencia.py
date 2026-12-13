"""Inferencia de hechos por subsunción (relación general ↔ particular).

Una norma general (p. ej. la que habla de «vías para automóviles») debe poder
aplicarse a hechos que satisfacen un concepto más específico (p. ej. una
autopista). Igualmente, un predicado específico (``es_automovil``) debe activar
el predicado general del que depende (``es_vehiculo_a_motor``). Sin esta
relación, Z3 nunca ve el solapamiento entre disposiciones y no puede detectar
incompatibilidades.

El vocabulario declara las subsunciones en una sección ``subsunciones``::

    subsunciones:
      - id: S-VIA-AUTOPISTA
        tipo: valor
        enum: TipoVia
        particular: autopista
        general: via_para_automoviles
        justificacion: "El anexo del RGC define la autopista como vía para automóviles."
        estado: propuesta_ia
      - id: S-PRED-AUTOMOVIL-MOTOR
        tipo: predicado
        variables: [v]
        particular: {pred: es_automovil, args: [v]}
        general: {pred: es_vehiculo_a_motor, args: [v]}
        justificacion: "Todo automóvil es vehículo a motor (anexo)."
        estado: propuesta_ia

Las reglas de tipo ``valor`` se expanden a una regla de predicado por cada
predicado de clasificación que use ese enum (p. ej. ``tiene_tipo_via``). El
cierre se calcula por punto fijo, de modo que las cadenas de subsunción
(``cuadriciclo_ligero → cuadriciclo → …``) también se propagan.

Ninguna subsunción se considera validada por el hecho de estar declarada: el
estado por defecto es ``propuesta_ia`` y requiere revisión humana.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

from auditoria.errores import ErrorDeVocabulario

ESTADOS = {"propuesta_ia", "revisada", "validada", "descartada"}


@dataclass(frozen=True)
class Subsuncion:
    """Regla ground de inferencia: si se cumple ``particular``, se deriva ``general``."""

    id: str
    particular: tuple[str, tuple[str, ...]]
    general: tuple[str, tuple[str, ...]]
    variables: frozenset[str]
    justificacion: str = ""
    estado: str = "propuesta_ia"
    origen: str = ""

    def derivar(self, atomo: str) -> str | None:
        """Devuelve el átomo general instanciado si ``atomo`` satisface el particular."""
        nombre, args = _parsear_atomo(atomo)
        nombre_p, args_p = self.particular
        if nombre != nombre_p or len(args) != len(args_p):
            return None
        entorno: dict[str, str] = {}
        for patron, valor in zip(args_p, args, strict=True):
            if patron in self.variables:
                anterior = entorno.get(patron)
                if anterior is not None and anterior != valor:
                    return None
                entorno[patron] = valor
            elif patron != valor:
                return None
        nombre_g, args_g = self.general
        valores = tuple(entorno.get(a, a) if a in self.variables else a for a in args_g)
        return f"{nombre_g}({','.join(valores)})"


def _parsear_atomo(atomo: str) -> tuple[str, tuple[str, ...]]:
    if not atomo.endswith(")") or "(" not in atomo:
        raise ErrorDeVocabulario(f"hecho no ground: {atomo!r}")
    nombre, resto = atomo.split("(", 1)
    interior = resto[:-1].strip()
    args = tuple(a.strip() for a in interior.split(",")) if interior else ()
    return nombre.strip(), args


def cerrar_hechos(
    hechos: set[str] | frozenset[str],
    subsunciones: tuple[Subsuncion, ...] | list[Subsuncion],
    max_iteraciones: int = 32,
) -> set[str]:
    """Calcula el cierre de ``hechos`` aplicando las subsunciones hasta punto fijo."""
    resultado = set(hechos)
    reglas = [s for s in subsunciones if s.estado != "descartada"]
    if not reglas:
        return resultado
    for _ in range(max_iteraciones):
        nuevos: set[str] = set()
        for atomo in resultado:
            for regla in reglas:
                derivado = regla.derivar(atomo)
                if derivado is not None:
                    nuevos.add(derivado)
        if nuevos <= resultado:
            return resultado
        resultado |= nuevos
    return resultado


# ---------------------------------------------------------------------------
# Carga y validación
# ---------------------------------------------------------------------------


def _leer_yaml(ruta: Path) -> dict[str, Any]:
    try:
        datos = yaml.safe_load(ruta.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:  # pragma: no cover - depende del fichero
        raise ErrorDeVocabulario(f"{ruta.name}: YAML inválido: {exc}") from exc
    if datos is None:
        return {}
    if not isinstance(datos, dict):
        raise ErrorDeVocabulario(f"{ruta.name}: se esperaba un objeto YAML")
    return datos


def leer_definiciones(raiz: Path) -> tuple[list[dict[str, Any]], dict[str, Any], dict[str, Any]]:
    """Lee las definiciones de subsunción, enums y predicados del vocabulario.

    Devuelve ``(definiciones, enums, predicados)``. Cada definición lleva su
    origen en la clave ``_origen`` para poder informar del fichero culpable.
    """
    ficheros = [raiz / "vocabulario" / "rgc.yaml"]
    extensiones = raiz / "vocabulario" / "extensiones"
    if extensiones.is_dir():
        ficheros.extend(sorted(extensiones.glob("*.yaml")))
    definiciones: list[dict[str, Any]] = []
    enums: dict[str, Any] = {}
    predicados: dict[str, Any] = {}
    for fichero in ficheros:
        if not fichero.exists():
            continue
        datos = _leer_yaml(fichero)
        enums.update(datos.get("enums") or {})
        predicados.update(
            {k: v for k, v in (datos.get("predicados") or {}).items() if k not in predicados}
        )
        for definicion in datos.get("subsunciones") or []:
            if isinstance(definicion, dict):
                copia = dict(definicion)
                copia["_origen"] = fichero.name
                definiciones.append(copia)
    return definiciones, enums, predicados


def _esquema_predicado(datos: Any, campo: str) -> tuple[str, tuple[str, ...]]:
    if not isinstance(datos, dict) or not isinstance(datos.get("pred"), str):
        raise ValueError(f"'{campo}' debe ser {{pred, args}}")
    args = datos.get("args") or []
    if not isinstance(args, list):
        raise ValueError(f"'{campo}.args' debe ser una lista")
    return datos["pred"], tuple(str(a) for a in args)


def _clasificadores(
    enum: str, predicados: dict[str, Any]
) -> list[tuple[str, tuple[str, ...]]]:
    """Predicados cuya firma incluye ``enum``, con el patrón de argumentos."""
    resultado: list[tuple[str, tuple[str, ...]]] = []
    for nombre, spec in predicados.items():
        args = spec.get("args") if isinstance(spec, dict) else None
        if not isinstance(args, list):
            continue
        for indice, tipo in enumerate(args):
            if tipo != enum:
                continue
            patron = tuple(
                f"$arg{j}" if j != indice else "$valor" for j in range(len(args))
            )
            resultado.append((nombre, patron))
    return resultado


def construir_subsunciones(
    definiciones: list[dict[str, Any]],
    enums: dict[str, Any],
    predicados: dict[str, Any],
) -> tuple[list[Subsuncion], list[str]]:
    """Normaliza y valida las definiciones. Devuelve ``(reglas, errores)``."""
    reglas: list[Subsuncion] = []
    errores: list[str] = []
    vistos: set[str] = set()
    for definicion in definiciones:
        origen = str(definicion.get("_origen", "vocabulario"))
        ident = str(definicion.get("id", "")).strip()
        etiqueta = f"[{origen}] subsunción '{ident or '(sin id)'}'"
        if not ident:
            errores.append(f"{etiqueta}: falta 'id'")
            continue
        if ident in vistos:
            errores.append(f"{etiqueta}: id duplicado")
            continue
        vistos.add(ident)
        estado = str(definicion.get("estado", "propuesta_ia"))
        if estado not in ESTADOS:
            errores.append(f"{etiqueta}: estado '{estado}' no válido")
            continue
        if estado == "descartada":
            continue
        justificacion = str(definicion.get("justificacion", "")).strip()
        if not justificacion:
            errores.append(f"{etiqueta}: falta 'justificacion' (toda subsunción es una hipótesis)")
        tipo = definicion.get("tipo")
        if tipo == "valor":
            errores.extend(
                _construir_valor(definicion, etiqueta, enums, predicados, estado, justificacion, origen, reglas)
            )
        elif tipo == "predicado":
            errores.extend(
                _construir_predicado(definicion, etiqueta, predicados, estado, justificacion, origen, reglas)
            )
        else:
            errores.append(f"{etiqueta}: 'tipo' debe ser 'valor' o 'predicado'")
    return reglas, errores


def _construir_valor(
    definicion: dict[str, Any],
    etiqueta: str,
    enums: dict[str, Any],
    predicados: dict[str, Any],
    estado: str,
    justificacion: str,
    origen: str,
    reglas: list[Subsuncion],
) -> list[str]:
    errores: list[str] = []
    enum = definicion.get("enum")
    particular = definicion.get("particular")
    general = definicion.get("general")
    if not isinstance(enum, str) or enum not in enums:
        return [f"{etiqueta}: enum '{enum}' no declarado"]
    if not isinstance(particular, str) or not isinstance(general, str):
        return [f"{etiqueta}: 'particular' y 'general' deben ser valores del enum"]
    if particular == general:
        return [f"{etiqueta}: particular y general coinciden"]
    valores = enums[enum]
    if isinstance(valores, dict):
        patron = valores.get("patron")
        if not patron:
            return [f"{etiqueta}: el enum '{enum}' no declara valores"]
        for valor in (particular, general):
            if not re.match(patron, valor):
                errores.append(f"{etiqueta}: '{valor}' no cumple el patrón de {enum}")
        return errores
    for valor in (particular, general):
        if valor not in valores:
            errores.append(f"{etiqueta}: '{valor}' no es un valor de {enum}")
    if errores:
        return errores
    clasificadores = _clasificadores(enum, predicados)
    if not clasificadores:
        return [f"{etiqueta}: ningún predicado clasifica el enum '{enum}'"]
    for nombre, patron in clasificadores:
        particular_args = tuple(particular if a == "$valor" else a for a in patron)
        general_args = tuple(general if a == "$valor" else a for a in patron)
        variables = frozenset(a for a in patron if a.startswith("$"))
        reglas.append(
            Subsuncion(
                id=f"{definicion['id']}:{nombre}",
                particular=(nombre, particular_args),
                general=(nombre, general_args),
                variables=variables,
                justificacion=justificacion,
                estado=estado,
                origen=origen,
            )
        )
    return errores


def _construir_predicado(
    definicion: dict[str, Any],
    etiqueta: str,
    predicados: dict[str, Any],
    estado: str,
    justificacion: str,
    origen: str,
    reglas: list[Subsuncion],
) -> list[str]:
    try:
        particular = _esquema_predicado(definicion.get("particular"), "particular")
        general = _esquema_predicado(definicion.get("general"), "general")
    except ValueError as exc:
        return [f"{etiqueta}: {exc}"]
    variables = definicion.get("variables") or []
    if not isinstance(variables, list) or not all(isinstance(v, str) for v in variables):
        return [f"{etiqueta}: 'variables' debe ser una lista de nombres"]
    conjunto = frozenset(variables)
    if particular[0] not in predicados or general[0] not in predicados:
        return [f"{etiqueta}: predicado no declarado"]
    if particular == general:
        return [f"{etiqueta}: particular y general coinciden"]
    no_ligadas = {a for a in general[1] if a in conjunto and a not in set(particular[1])}
    if no_ligadas:
        return [f"{etiqueta}: variables no ligadas en particular: {sorted(no_ligadas)}"]
    reglas.append(
        Subsuncion(
            id=str(definicion["id"]),
            particular=particular,
            general=general,
            variables=conjunto,
            justificacion=justificacion,
            estado=estado,
            origen=origen,
        )
    )
    return []


def cargar_subsunciones(raiz: Path) -> list[Subsuncion]:
    """Carga las subsunciones del vocabulario y falla si alguna es inválida."""
    definiciones, enums, predicados = leer_definiciones(raiz)
    reglas, errores = construir_subsunciones(definiciones, enums, predicados)
    if errores:
        raise ErrorDeVocabulario("; ".join(errores))
    return reglas


def validar_subsunciones(
    definiciones: list[dict[str, Any]],
    enums: dict[str, Any],
    predicados: dict[str, Any],
) -> list[str]:
    """Valida sin lanzar excepción (para el linter del vocabulario)."""
    _, errores = construir_subsunciones(definiciones, enums, predicados)
    return errores
