import math

NEGRO = (38, 38, 46)
GRIS_REJILLA = (95, 95, 110)

RADIO = 7
TRAMO_RECTO = 2
ALTURA = 13


def elegir_color(x, y, z):
    """Las líneas de la rejilla son más claras que el fondo."""
    angulo = math.degrees(math.atan2(z, x)) % 360
    linea_vertical = angulo % 30 < 9
    linea_horizontal = y % 3 == 0

    if linea_vertical or linea_horizontal:
        return GRIS_REJILLA
    return NEGRO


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
