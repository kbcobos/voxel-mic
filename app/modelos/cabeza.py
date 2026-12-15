import math

GRIS_CLARO = (205, 205, 220)
GRIS_REJILLA = (80, 80, 100)
VIOLETA = (170, 80, 255)

RADIO = 8
TRAMO_RECTO = 4
ALTURA = 8


def elegir_color(x, y, z):
    """Decide el color de un cubito según su posición."""
    if -1 <= y <= 0:
        return VIOLETA

    angulo = math.degrees(math.atan2(z, x)) % 360
    linea_vertical = angulo % 30 < 9
    linea_horizontal = y % 4 == 0

    if linea_vertical or linea_horizontal:
        return GRIS_CLARO
    return GRIS_REJILLA


def crear_cabeza():
    """Recorre un bloque y se queda solo con la cáscara de la cápsula."""
    voxels = []
    alto = RADIO + TRAMO_RECTO

    for x in range(-RADIO, RADIO + 1):
        for y in range(-alto, alto + 1):
            for z in range(-RADIO, RADIO + 1):
                # En el tramo recto, la altura no suma distancia
                y_curva = max(abs(y) - TRAMO_RECTO, 0)
                distancia = (x * x + y_curva * y_curva + z * z) ** 0.5

                if RADIO - 1.2 <= distancia <= RADIO + 0.3:
                    color = elegir_color(x, y, z)
                    voxels.append((x, y + ALTURA, z, color))
    return voxels
