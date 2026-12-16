import math

import pygame

from app import config
from app.modelos.microfono import crear_microfono
from app.motor import dibujar
from app.texto import dibujar_texto


def main():
    pygame.init()
    pantalla = pygame.display.set_mode((config.ANCHO, config.ALTO))
    pygame.display.set_caption("voxel-mic")
    reloj = pygame.time.Clock()
    voxels = crear_microfono()

    corriendo = True
    while corriendo:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                corriendo = False

        segundos = pygame.time.get_ticks() / 1000
        angulo = segundos * config.VELOCIDAD_GIRO
        flotacion = math.sin(segundos * 2) * config.ALTURA_FLOTACION

        pantalla.fill(config.FONDO)
        dibujar(pantalla, voxels, angulo, flotacion)
        dibujar_texto(pantalla, config.DEDICATORIA, config.ALTURA_TEXTO)
        pygame.display.flip()
        reloj.tick(config.FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
