from app.modelos.figuras import crear_disco

GRIS_OSCURO = (70, 70, 85)
VIOLETA = (170, 80, 255)


def crear_base():
    """Dos discos grises y un borde violeta en el medio."""
    base = []
    base += crear_disco(-20, 12, GRIS_OSCURO)
    base += crear_disco(-19, 12, VIOLETA)
    base += crear_disco(-18, 10, GRIS_OSCURO)
    return base
