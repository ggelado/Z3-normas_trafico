"""Motores de verificación."""

from auditoria.motores.motor_a import MotorA
from auditoria.motores.motor_b import MotorB
from auditoria.motores.motor_c import MotorC
from auditoria.motores.motor_d import MotorD
from auditoria.motores.motor_e import MotorE
from auditoria.motores.motor_f import MotorF
from auditoria.motores.motor_g import MotorG
from auditoria.motores.motor_h import MotorH
from auditoria.motores.motor_i import MotorI
from auditoria.motores.motor_t import MotorT

__all__ = [
    "MotorA",
    "MotorB",
    "MotorC",
    "MotorD",
    "MotorE",
    "MotorF",
    "MotorG",
    "MotorH",
    "MotorI",
    "MotorT",
    "MOTORES_POR_ID",
]

MOTORES_POR_ID = {
    "A": MotorA,
    "B": MotorB,
    "C": MotorC,
    "D": MotorD,
    "E": MotorE,
    "F": MotorF,
    "G": MotorG,
    "H": MotorH,
    "I": MotorI,
    "T": MotorT,
}
