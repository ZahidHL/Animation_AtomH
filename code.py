import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.colors import LogNorm
from scipy.special import genlaguerre, factorial, sph_harm

plt.style.use('dark_background')

a0 = 1.0  # Radio de Bohr en a.u.

def radial_wavefunction(n, l, r):
    rho = 2.0 * r / (n * a0)
    norm = np.sqrt((2.0 / (n * a0))**3 * factorial(n - l - 1) / (2.0 * n * factorial(n + l)))
    laguerre = genlaguerre(n - l - 1, 2 * l + 1)(rho)
    return norm * (rho**l) * np.exp(-rho / 2.0) * laguerre

def hydrogen_wavefunction(n, l, m, r, theta, phi, t):
    E_n = -0.5 / (n**2)  # Energía en Hartrees
    R = radial_wavefunction(n, l, r)
    Y = sph_harm(m, l, phi, theta)
    temporal_phase = np.exp(-1j * E_n * t)
    return R * Y * temporal_phase

# Malla 2D (phi = 0)
grid_size = 300
r_max = 30.0

x = np.linspace(-r_max, r_max, grid_size)
z = np.linspace(-r_max, r_max, grid_size)
X, Z = np.meshgrid(x, z)

R = np.sqrt(X**2 + Z**2)
Theta = np.arccos(np.divide(Z, R, out=np.zeros_like(R), where=R != 0))
Phi = np.zeros_like(R)

# (n, l, m)
states = [
    (1, 0, 0),
    (2, 0, 0),
    (2, 1, -1),
    (2, 1, 0),
    (2, 1, 1),
    (3, 0, 0),
    (3, 1, -1),
    (3, 1, 0),
    (3, 1, 1),
    (3, 2, -2),
    (3, 2, -1),
    (3, 2, 0),
    (3, 2, 1),
    (3, 2, 2),
    (4, 1, 0),
    (4, 2, 0),
    (4, 3, -3),
    (4, 3, 0),
    (4, 3, 3),
]

# Figura con fondo negro
fig, ax = plt.subplots(figsize=(7, 6), facecolor='black')
ax.set_facecolor('black')

ax.set_autoscale_on(False)
ax.set_xlim(-r_max, r_max)
ax.set_ylim(-r_max, r_max)

fig.subplots_adjust(top=0.90, bottom=0.12, left=0.12, right=0.88)

# 1 segundo a 60 fps
frames_per_transition = 60
total_states = len(states)
total_frames = (total_states - 1) * frames_per_transition

# Imagen inicial
n_init, l_init, m_init = states[0]
psi_init = hydrogen_wavefunction(n_init, l_init, m_init, R, Theta, Phi, t=0)
density_init = np.abs(psi_init)**2

VMIN_LOG = 1e-6
VMAX_LOG = 1e-2

im = ax.imshow(
    density_init,
    extent=[-r_max, r_max, -r_max, r_max],
    origin='lower',
    cmap='magma',
    norm=LogNorm(vmin=VMIN_LOG, vmax=VMAX_LOG)
)

# Titulo y etiquetas
title_text = ax.set_title("", fontsize=12, color='white')
ax.set_xlabel(r"$x\ (a_0)$", color='white', fontsize=11)
ax.set_ylabel(r"$z\ (a_0)$", color='white', fontsize=11)

# Colorbar con etiqueta en MatText
cbar_label = r"$|\Psi(r, t)|^2\ (\mathrm{escala\ log})$"
cbar = fig.colorbar(im, ax=ax)
cbar.set_label(cbar_label, color='white', fontsize=11)
cbar.ax.yaxis.set_tick_params(color='white')
plt.setp(plt.getp(cbar.ax.axes, 'yticklabels'), color='white')

def update(frame):
    idx = frame // frames_per_transition
    if idx >= total_states - 1:
        idx = total_states - 2
        
    progress = (frame % frames_per_transition) / frames_per_transition
    
    alpha = 0.5 * np.pi * (1 - np.cos(progress * np.pi)) / 2.0
    
    n1, l1, m1 = states[idx]
    n2, l2, m2 = states[idx + 1]
    
    t = frame * 0.5
    
    psi1 = hydrogen_wavefunction(n1, l1, m1, R, Theta, Phi, t)
    psi2 = hydrogen_wavefunction(n2, l2, m2, R, Theta, Phi, t)
    
    psi_total = np.cos(alpha) * psi1 + np.sin(alpha) * psi2
    density = np.abs(psi_total)**2
    
    density = np.maximum(density, 1e-12)
    
    im.set_data(density)
        
    n_curr, l_curr, m_curr = (n1, l1, m1) if progress < 0.5 else (n2, l2, m2)
    title_text.set_text(rf"$n = {n_curr}, \quad l = {l_curr}, \quad m = {m_curr}$")
        
    return [im, title_text]

ani = animation.FuncAnimation(
    fig, 
    update, 
    frames=total_frames, 
    interval=16.67,  # Previsualizacion a 60 fps
    blit=False
)

# Video como MP4
print("Guardando video")
ani.save(
    "hidrogeno.mp4", 
    writer="ffmpeg", 
    fps=60, 
    dpi=200, 
    savefig_kwargs={'facecolor': 'black'}
)
print("¡Video guardado!")

plt.show()