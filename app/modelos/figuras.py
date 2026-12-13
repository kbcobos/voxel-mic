def crear_disco(altura_y, radio, color):
    """Crea un círculo relleno, acostado, a una altura dada."""
    voxels = []
    for x in range(-radio, radio + 1):
        for z in range(-radio, radio + 1):
            if x * x + z * z <= radio * radio:
                voxels.append((x, altura_y, z, color))
    return voxels
