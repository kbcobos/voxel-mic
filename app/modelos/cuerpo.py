from app.modelos.figuras import crear_disco

NEGRO = (45, 45, 55)
CELESTE = (40, 190, 220)

ABAJO = -22
ARRIBA = 5


def crear_cuerpo():
    """Apila discos; el mango se afina hacia abajo."""
    cuerpo = []
    for altura in range(ABAJO, ARRIBA):
        if 0 <= altura <= 3:
            cuerpo += crear_disco(altura, 5, CELESTE)
        elif altura > -8:
            cuerpo += crear_disco(altura, 4, NEGRO)
        else:
            cuerpo += crear_disco(altura, 3, NEGRO)
    return cuerpo
