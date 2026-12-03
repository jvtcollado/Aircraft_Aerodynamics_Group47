import subprocess
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
import os

# Paths
XFOIL = Path("C:\\Users\\lrina\\OneDrive - Delft University of Technology\\Software\\Panel Method Software\\XFOIL6.99\\xfoil.exe")
SCRIPT_DIR = Path(__file__).resolve().parent

AIRFOIL = "4424"
datadir = SCRIPT_DIR / f"PolarData"
plotdir = SCRIPT_DIR / f"PolarPlots"

# Create directories
datadir.mkdir(parents=True, exist_ok=True)
plotdir.mkdir(parents=True, exist_ok=True)

compute = False

# Compute the polars

commands = f'''NACA {AIRFOIL}
OPER
VISC
1.5e6
ITER 100
PACC
polar.txt

ASEQ -6 18 0.5
PACC
'''

for alpha in range(0, 5, 4):
    commands += f'''ALFA {alpha}
    DUMP data_{alpha}.txt
    '''

commands += f'''PACC
    cl0.4.txt

    CL 0.4
    PACC

    QUIT
    '''

if compute:
    os.remove(datadir / 'polar.txt')
    os.remove(datadir / 'data_0.txt')
    os.remove(datadir / 'data_4.txt')
    os.remove(datadir / 'cl0.4.txt')
    print("Running Sims")
    result = subprocess.run(
        [str(XFOIL)],
        input=commands,
        text=True,
        capture_output=True,
        cwd=datadir
    )

    # Check execution
    print(result.stdout)

    if result.returncode != 0:
        print("XFOIL returned an error:")
        print(result.stderr)
    else:
        print(f"Polar saved to: {datadir / 'polar.txt'}")

print("Plotting")

# Plot the polar for the XFOIL results

# Load data from the output file
data = np.loadtxt(datadir / "polar.txt", skiprows=12)  # Skip the header lines
cL = data[:, 1]
cD = data[:, 2]

fig, ax = plt.subplots(figsize=(7, 4.5))
ax.plot(cL, cD)
ax.set_xlabel('$C_l$')
ax.set_ylabel('$C_d$')
ax.set_title(f'Drag Polar for NACA {AIRFOIL}')
ax.grid(alpha=0.5)

plt.tight_layout()
fig.savefig(plotdir / f"polar.png", dpi=300, bbox_inches='tight')

# Plot the transition point vs alpha
alpha = data[:, 0]
xTr = data[:, 5]

fig, ax = plt.subplots(figsize=(7, 4.5))
ax.plot(alpha, xTr)
ax.set_xlabel('$\\alpha$')
ax.set_ylabel('$x/c_{tr}$')
ax.set_title(f'Transition Point on Suction Side for NACA {AIRFOIL}')
ax.grid(alpha=0.5)

plt.tight_layout()
fig.savefig(plotdir / f"xtr.png", dpi=300, bbox_inches='tight')

# Plot friction coefficient on suction side
cf_dat_0 = np.loadtxt(datadir / "data_0.txt", skiprows=1)
x_0 = cf_dat_0[:, 1]
LE_0 = np.argmin(x_0)
cf_0 = cf_dat_0[:, 6]

cf_dat_4 = np.loadtxt(datadir / "data_4.txt", skiprows=1)
x_4 = cf_dat_4[:, 1]
LE_4 = np.argmin(x_4)
cf_4 = cf_dat_4[:, 6]

fig, ax = plt.subplots(figsize=(7, 4.5))
ax.plot(x_0[:LE_0], cf_0[:LE_0], label='$\\alpha = 0\\degree$')
ax.plot(x_4[:LE_4], cf_4[:LE_4], label='$\\alpha = 4\\degree$')
ax.set_xlabel('x/c')
ax.set_ylabel('$C_f$')
ax.set_title(f'Friction Coefficient Distribution on Suction Side for NACA {AIRFOIL}')
ax.grid(alpha=0.5)
ax.legend()

plt.tight_layout()
fig.savefig(plotdir / f"cf.png", dpi=300, bbox_inches='tight')


cD04 = np.loadtxt(datadir / "cl0.4.txt", skiprows=12)[2]
print(f"Cl/Cd for Cl = 0.4 is {0.4/cD04:.3f}")