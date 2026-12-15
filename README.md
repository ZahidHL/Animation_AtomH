# Visualización Animada de Orbitales de Hidrógeno

Animación en Python que muestra la evolución de la densidad de probabilidad electrónica ${|\Psi(r, t)|}^2$ de orbitales del átomo de hidrógeno, con transiciones suaves entre estados cuánticos.

https://www.instagram.com/reel/DbqZ9_Muz07/?utm_source=ig_web_copy_link&dmpr=MzRlODBiNWFlZA==&avpt=MzRlODBiNWFlZA==

## Descripción

El script resuelve la ecuación de Schrödinger del átomo de hidrógeno en unidades atómicas y renderiza una sección transversal 2D (plano $xz$, $\phi =0$) de la densidad electrónica. Las transiciones entre estados se animan mediante superposiciones coherentes:

$$
\psi_{\text{total}}(t) = \cos(\alpha)\cdot\psi_1(t) + \sin(\alpha)\cdot\psi_2(t)
$$

donde $\alpha$ varía suavemente de $0$ a $\pi/2$, y cada función de onda incluye su fase temporal $$e^{-i \cdot E_n \cdot t}$$.

## Características

- 19 estados cuánticos: desde $(1, 0, 0)$ hasta orbitales $4f$
- Escala logarítmica de densidad (cmap `magma`)
- 60 fps, 1080 frames totales ($~18$ segundos de video)
- Fondo negro, alta resolución (200 dpi)
- Título dinámico con $(n, l, m)$
- Salida: `hidrogeno.mp4`

## Requisitos

- Python 3.8+
- numpy
- matplotlib
- scipy
- **ffmpeg** (instalado en el sistema y accesible en PATH)

Instalación de dependencias Python:

```bash
pip install numpy matplotlib scipy
```

Instalación de ffmpeg (según sistema operativo):

```bash
# Ubuntu / Debian
sudo apt install ffmpeg

# macOS
brew install ffmpeg

# Windows (con chocolatey)
choco install ffmpeg
```

## Uso

```bash
python code.py
```

El script:
1. Calcula las funciones de onda en una malla 300×300
2. Genera la animación frame a frame
3. Guarda `hidrogeno.mp4` en el directorio actual
4. Muestra la figura al finalizar

## Parámetros configurables

| Variable | Valor por defecto | Descripción |
|---|---|---|
| `grid_size` | 300 | Resolución de la malla 2D |
| `r_max` | 30.0 | Radio máximo (en $$a_0$$) |
| `frames_per_transition` | 60 | Frames por transición ($$~1 s$$) |
| `VMIN_LOG` / `VMAX_LOG` | 1e-6 / 1e-2 | Rango de la escala $$log$$ |
| `states` | lista de 19 tuplas | Estados $$(n, l, m)$$ a recorrer |
| `dpi` | 200 | Resolución del video |
| `fps` | 60 | Cuadros por segundo |

## Fundamento físico

- **Unidades atómicas**: $$a_0=1, \hbar = m_e = e = 1$$
- **Energía**: $$E_n = -\frac{1}{2n^2}\ \text{Hartrees}$$
- **Parte radial**: $$R_{nl}(r) = N\,\rho^l\,e^{-\rho/2}\,L_{n-l-1}^{2l+1}(\rho), \quad \rho = \frac{2r}{n a_0}$$
- **Parte angular**: armónicos esféricos $$|\Psi(r,t)|^2 = |R_{nl}(r)\,Y_l^m(\theta,\phi)\,e^{-iE_n t}|^2$$
- **Fase temporal**: $$e^{-i \cdot E_n \cdot t}$$

## Notas

- El renderizado completo puede tardar varios minutos dependiendo del CPU.
- Si `ffmpeg` no está en el PATH, `ani.save()` lanzará un error.
- Para previsualizar sin guardar, comenta la línea `ani.save(...)`.

## Licencia

Uso libre para fines educativos.
