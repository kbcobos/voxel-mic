from app.modelos.cabeza import crear_cabeza
from app.modelos.cuerpo import crear_cuerpo


def crear_microfono():
    return crear_cuerpo() + crear_cabeza()
