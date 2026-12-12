"""Recuento del vocabulario efectivo (núcleo + extensiones)."""

from pathlib import Path

from auditoria.autoria.vocab import cargar_vocab


def main() -> None:
    v = cargar_vocab(Path("."))
    print(f"sorts={len(v.sorts)} enums={len(v.enums)} funciones={len(v.funciones)} "
          f"predicados={len(v.predicados)} acciones={len(v.acciones)} alias={len(v.alias)}")
    print(f"errores={len(v.errores)} avisos={len(v.avisos)}")


if __name__ == "__main__":
    main()
