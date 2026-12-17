# Voxel-mic

Un micrófono 3D hecho de cubitos (voxels) que flota y gira entre luces de neón, con una dedicatoria escrita en letras de cubitos. Hecho **solo con Python y pygame**, sin motores 3D ni librerías gráficas extra.

![Captura de voxel-mic](docs/captura.png)

> Proyecto de fan, hecho con cariño para Gaspi. Diseño propio, inspirado en el micrófono de SingStar (PlayStation). No es oficial ni está afiliado a Gaspi, SingStar ni PlayStation.

## Qué hace

- Dibuja un micrófono de mano en 3D con más de 2000 cubitos.
- Lo hace girar, ladearse y flotar suavemente.
- Aplica perspectiva y sombreado simple según la profundidad.
- Escribe "GASPI" con letras dibujadas a mano en una grilla.
- Agrega un resplandor neón que late y partículas que suben.

## Tecnologías

- Python 3
- pygame-ce

## Cómo ejecutarlo

```bash
git clone https://github.com/TU-USUARIO/voxel-mic.git
cd voxel-mic
python -m venv .venv
.venv\Scripts\activate        # en Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

## Cómo funciona

1. Cada pieza es una lista de voxels `(x, y, z, color)`.
2. `motor.py` rota cada punto con seno y coseno y le aplica perspectiva.
3. Los cubitos se ordenan de atrás hacia adelante para que lo cercano tape lo lejano.
4. `main.py` repite todo 60 veces por segundo, cambiando el ángulo y la altura.
