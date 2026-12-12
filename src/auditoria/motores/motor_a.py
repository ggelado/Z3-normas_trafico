"""Motor A · Consistencia y contradicciones (C1–C5)."""

from __future__ import annotations

from itertools import combinations
from typing import TypedDict

from auditoria.formal.base import (
    CONTRARIAS,
    BaseFormal,
    ReglaFormal,
    formula_satisfacible,
)
from auditoria.modelo.formula import Formula
from auditoria.motores.comun import (
    ResultadoMotor,
    Severidad,
    hallazgo,
    resultado,
)


def _contrarias(mod_a: str, mod_b: str) -> bool:
    return (mod_a, mod_b) in CONTRARIAS or (mod_b, mod_a) in CONTRARIAS


def _conjuncion(a: Formula, b: Formula) -> Formula:
    return Formula.model_validate({"and": [a.a_dict(), b.a_dict()]})


class _DatosConflicto(TypedDict):
    escenarios: set[str]
    modalidades: set[str]
    regla_a: ReglaFormal
    regla_b: ReglaFormal


class MotorA:
    nombre = "Consistencia y contradicciones"

    def evaluar(self, base: BaseFormal) -> ResultadoMotor:
        reglas = sorted(base.reglas_vigentes(base.fecha_corte), key=lambda r: r.id)
        aplicables_por_escenario = {
            escenario.id: base.aplicables(escenario, base.fecha_corte)
            for escenario in base.escenarios
        }

        # (id_a, id_b, accion) -> escenarios y modalidades observadas
        conflictos: dict[tuple[str, str, str], _DatosConflicto] = {}
        diferencias: dict[tuple[str, str, str], set[str]] = {}
        for escenario in sorted(base.escenarios, key=lambda e: e.id):
            aplicables = sorted(
                aplicables_por_escenario[escenario.id], key=lambda r: r.id
            )
            for regla_a, regla_b in combinations(aplicables, 2):
                acciones_a = {a.accion: a.modalidad for a in regla_a.acciones}
                acciones_b = {a.accion: a.modalidad for a in regla_b.acciones}
                for accion in sorted(set(acciones_a) & set(acciones_b)):
                    mod_a = acciones_a[accion]
                    mod_b = acciones_b[accion]
                    if mod_a == mod_b:
                        continue
                    clave = (regla_a.id, regla_b.id, accion)
                    if _contrarias(mod_a, mod_b):
                        datos = conflictos.setdefault(
                            clave,
                            {
                                "escenarios": set(),
                                "modalidades": set(),
                                "regla_a": regla_a,
                                "regla_b": regla_b,
                            },
                        )
                        datos["escenarios"].add(escenario.id)
                        datos["modalidades"].add(f"{mod_a} / {mod_b}")
                    else:
                        diferencias.setdefault(clave, set()).add(escenario.id)

        hallazgos = []
        for indice, ((id_a, id_b, accion), datos) in enumerate(
            sorted(conflictos.items())
        ):
            regla_a = datos["regla_a"]
            regla_b = datos["regla_b"]
            escenarios = sorted(datos["escenarios"])
            modalidades = sorted(datos["modalidades"])

            conjunto_a = {
                e.id
                for e in base.escenarios
                if regla_a.disposicion.vigente_en(base.fecha_corte)
                and regla_a.aplicable(e)
            }
            conjunto_b = {
                e.id
                for e in base.escenarios
                if regla_b.disposicion.vigente_en(base.fecha_corte)
                and regla_b.aplicable(e)
            }
            mecanismo = base.mecanismo_prevalencia(
                regla_a.disposicion, regla_b.disposicion
            )
            if mecanismo:
                codigo = "C5"
                titulo = "Conflicto con prevalencia identificada"
                descripcion = (
                    f"{id_a} y {id_b} son incompatibles sobre '{accion}' en "
                    f"{', '.join(escenarios)}. Se identifica un mecanismo de "
                    f"prevalencia ({mecanismo}); la incompatibilidad se conserva "
                    "como evidencia y no se elimina del informe."
                )
                severidad: Severidad = "media"
            elif conjunto_a == conjunto_b and conjunto_a:
                codigo = "C1"
                titulo = "Contradicción directa"
                descripcion = (
                    f"{id_a} y {id_b} tienen consecuencias contrarias sobre "
                    f"'{accion}' en los mismos escenarios ({', '.join(escenarios)})."
                )
                severidad = "alta"
            else:
                codigo = "C2"
                titulo = "Contradicción condicionada"
                descripcion = (
                    f"{id_a} y {id_b} tienen consecuencias contrarias sobre "
                    f"'{accion}' solo en {', '.join(escenarios)}."
                )
                severidad = "alta"

            primer_escenario = base.escenario_por_id(escenarios[0])
            core = (
                base.core_contradiccion(primer_escenario, base.fecha_corte)
                if primer_escenario is not None
                else []
            )
            hallazgos.append(
                hallazgo(
                    "A",
                    codigo,
                    titulo,
                    descripcion,
                    severidad=severidad,
                    disposiciones=[id_a, id_b],
                    escenarios=escenarios,
                    evidencia={
                        "accion": accion,
                        "modalidades": modalidades,
                        "escenarios": escenarios,
                        "core": core,
                        "supuesto_a": regla_a.disposicion.supuesto.descripcion,
                        "supuesto_b": regla_b.disposicion.supuesto.descripcion,
                    },
                    mecanismo_prevalencia=mecanismo,
                    indice=indice,
                )
            )

        # C3 · posible conflicto: modalidades contrarias sin solapamiento en Q,
        # pero con guardas simbólicamente compatibles.
        conflictos_ids = {(id_a, id_b, accion) for id_a, id_b, accion in conflictos}
        for indice, (regla_a, regla_b) in enumerate(
            combinations(reglas, 2), start=len(hallazgos)
        ):
            acciones_a = {a.accion: a.modalidad for a in regla_a.acciones}
            acciones_b = {a.accion: a.modalidad for a in regla_b.acciones}
            for accion in sorted(set(acciones_a) & set(acciones_b)):
                if not _contrarias(acciones_a[accion], acciones_b[accion]):
                    continue
                if (regla_a.id, regla_b.id, accion) in conflictos_ids:
                    continue
                compatible = formula_satisfacible(
                    _conjuncion(
                        base.guarda(regla_a.disposicion),
                        base.guarda(regla_b.disposicion),
                    )
                )
                if not compatible:
                    continue
                hallazgos.append(
                    hallazgo(
                        "A",
                        "C3",
                        "Posible conflicto",
                        (
                            f"{regla_a.id} y {regla_b.id} tienen modalidades "
                            f"contrarias sobre '{accion}' y guardas compatibles, "
                            "pero ningún escenario de Q las activa a la vez. "
                            "Alerta de revisión, no contradicción demostrada."
                        ),
                        severidad="baja",
                        disposiciones=[regla_a.id, regla_b.id],
                        evidencia={
                            "accion": accion,
                            "modalidades": [
                                acciones_a[accion],
                                acciones_b[accion],
                            ],
                            "guardas_compatibles": True,
                            "solapamiento_en_q": False,
                        },
                        indice=indice,
                    )
                )

        # C4 · diferencia no contradictoria.
        for indice, ((id_a, id_b, accion), escenarios_diff) in enumerate(
            sorted(diferencias.items()), start=len(hallazgos)
        ):
            if (id_a, id_b, accion) in conflictos_ids:
                continue
            hallazgos.append(
                hallazgo(
                    "A",
                    "C4",
                    "Diferencia no contradictoria",
                    (
                        f"{id_a} y {id_b} regulan '{accion}' con modalidades "
                        "distintas pero compatibles en los escenarios observados."
                    ),
                    severidad="informativa",
                    disposiciones=[id_a, id_b],
                    escenarios=sorted(escenarios_diff),
                    evidencia={"accion": accion, "escenarios": sorted(escenarios_diff)},
                    indice=indice,
                )
            )

        inconsistentes = [
            e.id for e in base.escenarios if not base.es_consistente(e, base.fecha_corte)
        ]
        if inconsistentes and not conflictos:
            hallazgos.append(
                hallazgo(
                    "A",
                    "C3",
                    "Inconsistencia sin par identificado",
                    (
                        "Z3 detecta inconsistencia en "
                        f"{', '.join(inconsistentes)} sin un par de reglas "
                        "contrarias identificable; puede deberse a una "
                        "formalización errónea o a una interacción de varias reglas."
                    ),
                    severidad="media",
                    escenarios=inconsistentes,
                    evidencia={"escenarios_inconsistentes": inconsistentes},
                    indice=len(hallazgos),
                )
            )

        conteo = {
            codigo: sum(1 for h in hallazgos if h.codigo == codigo)
            for codigo in ("C1", "C2", "C3", "C4", "C5")
        }
        resumen = (
            "Sin contradicciones detectadas en Q."
            if not any(conteo[c] for c in ("C1", "C2", "C3", "C5"))
            else (
                "Contradicciones: "
                + ", ".join(f"{c}={n}" for c, n in conteo.items() if n)
            )
        )
        return resultado(
            "A",
            self.nombre,
            resumen,
            hallazgos,
            metricas={
                "reglas": len(reglas),
                "escenarios": len(base.escenarios),
                "pares_con_conflicto": len(conflictos),
                "conteo": conteo,
                "escenarios_inconsistentes": inconsistentes,
            },
            limitaciones=[
                "El resultado es relativo al universo Q y a las formalizaciones.",
                "Los cores no son únicos; se reporta uno minimal.",
                "C5 identifica un mecanismo de prevalencia, no una calificación definitiva.",
            ],
        )
