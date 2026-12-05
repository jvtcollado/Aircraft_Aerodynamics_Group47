import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

# Extract airfoil coordinates from .dat files
SCRIPT_DIR = Path(__file__).resolve().parent
plotdir = SCRIPT_DIR / "Plots"
airfoildir = SCRIPT_DIR / "airfoils"
naca4412 = np.loadtxt(airfoildir / 'naca4412.dat', skiprows=1)
mod = np.loadtxt(airfoildir / 'naca4412mod.dat', skiprows=1)

# Plot airfoils on the same plot
plt.figure(figsize=(10, 5))
plt.plot(naca4412[:, 0], naca4412[:, 1], '--', label='NACA 4412', color='blue')
plt.plot(mod[:, 0], mod[:, 1], label='Modified NACA 4412', color='orange')
plt.axis('equal')
plt.xlabel('x/c')
plt.ylabel('y/c')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(plotdir / "airfoil_comparison.png", dpi=300, bbox_inches='tight')