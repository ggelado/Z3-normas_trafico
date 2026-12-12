"""Interfaz de línea de comandos del sistema de auditoría."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path
from typing import cast

from auditoria.corpus.cargador import cargar_corpus
from auditoria.errores import AuditoriaError
from auditoria.formal.base import BaseFormal
from auditoria.informes.generador import generar_informe
from auditoria.orquestacion import ejecutar_pipeline


def _fecha(valor: str) -> date:
    from datetime import date as _date

    return _date.fromisoformat(valor)


def cmd_check(args: argparse.Namespace) -> int:
    try:
        corpus = cargar_corpus(args.corpus, validar=not args.sin_validar)
    except AuditoriaError as exc:
        print(f"Error de carga: {exc}", file=sys.stderr)
        return 2

    fecha_corte = _fecha(args.fecha_corte)
    fecha_hechos = _fecha(args.fecha_hechos) if args.fecha_hechos else None

    try:
        base = BaseFormal(corpus, fecha_corte, fecha_hechos)
    except AuditoriaError as exc:
        print(f"Error de formalización: {exc}", file=sys.stderr)
        return 3

    resultados = ejecutar_pipeline(base, args.motores)
    informe = generar_informe(base, resultados)

    salida = Path(args.salida) if args.salida else None
    if salida:
        salida.parent.mkdir(parents=True, exist_ok=True)
        with salida.open("w", encoding="utf-8") as fh:
            json.dump(informe.a_dict(), fh, ensure_ascii=False, indent=2)
        print(f"Informe escrito en {salida}")
    else:
        print(json.dumps(informe.a_dict(), ensure_ascii=False, indent=2))

    total = sum(len(r.hallazgos) for r in resultados.values())
    if total:
        print(f"\n{total} hallazgo(s) de revisión.", file=sys.stderr)
    return 0


def cmd_analyze(args: argparse.Namespace) -> int:
    """Alias de check con salida Markdown legible."""
    try:
        corpus = cargar_corpus(args.corpus, validar=not args.sin_validar)
    except AuditoriaError as exc:
        print(f"Error de carga: {exc}", file=sys.stderr)
        return 2

    fecha_corte = _fecha(args.fecha_corte)
    fecha_hechos = _fecha(args.fecha_hechos) if args.fecha_hechos else None

    try:
        base = BaseFormal(corpus, fecha_corte, fecha_hechos)
    except AuditoriaError as exc:
        print(f"Error de formalización: {exc}", file=sys.stderr)
        return 3

    resultados = ejecutar_pipeline(base, args.motores)
    informe = generar_informe(base, resultados)

    salida = Path(args.salida) if args.salida else None
    texto = informe.markdown()
    if salida:
        salida.parent.mkdir(parents=True, exist_ok=True)
        salida.write_text(texto, encoding="utf-8")
        print(f"Informe escrito en {salida}")
    else:
        print(texto)

    total = sum(len(r.hallazgos) for r in resultados.values())
    if total:
        print(f"\n{total} hallazgo(s) de revisión.", file=sys.stderr)
    return 0


def construir_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="auditoria", description="Auditoría lógica y jurídica de normativa con Z3")
    sub = parser.add_subparsers(dest="comando", required=True)

    for nombre, funcion, ayuda in (
        ("check", cmd_check, "Ejecuta la verificación y emite un informe JSON."),
        ("analyze", cmd_analyze, "Ejecuta la verificación y emite un informe Markdown."),
    ):
        p = sub.add_parser(nombre, help=ayuda)
        p.add_argument("--corpus", required=True, help="Directorio del corpus a auditar.")
        p.add_argument("--fecha-corte", required=True, help="Fecha de corte del ordenamiento (ISO 8601).")
        p.add_argument("--fecha-hechos", help="Fecha de comisión de los hechos (ISO 8601).")
        p.add_argument("--salida", help="Fichero de salida (por defecto stdout).")
        p.add_argument("--motores", nargs="*", default=None, help="Motores a ejecutar (A, B, C, D, E, F, G, H, I, T).")
        p.add_argument("--sin-validar", action="store_true", help="No validar artefactos contra esquemas.")
        p.set_defaults(func=funcion)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = construir_parser()
    args = parser.parse_args(argv)
    return cast(int, args.func(args))


if __name__ == "__main__":
    sys.exit(main())
