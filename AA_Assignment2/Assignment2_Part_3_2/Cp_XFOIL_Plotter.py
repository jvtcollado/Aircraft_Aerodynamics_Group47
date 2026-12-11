import subprocess
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

XFOIL = Path("C:\\Users\\jvtco\\OneDrive\\Bureaublad\\AEROSPACE ENGINEERING\\YEAR 2 - AE\\Q1 - Y2\\ADSEE II - Y2Q1\\Panel Methods\\XFOIL6.99\\xfoil.exe")
AIRFOIL = "4424" # Shouldn't this be be 4412?
datadir = Path(f"CpData\\NACA_{AIRFOIL}_data")
plotdir = Path(f"CpPlots\\NACA_{AIRFOIL}_plots")
AOA = [0, 5, 10]  # Angles of attack in deg


# Compute the Cp distribution for three different angles of attack for the NACA 4412 airfoil.
for aoa in AOA:
    print(f"ANGLE OF ATTACK {aoa} DEG")
    commands = f'''NACA {AIRFOIL}

    OPER
    ALFA {aoa}
    CPWR {datadir / f"Cp_{aoa}deg.txt"}

    QUIT
    '''
    subprocess.run([XFOIL], input=commands, text=True, capture_output=True)


# Plot the Cp Distribution for the XFOIL results


for aoa in AOA:
    fig, ax = plt.subplots(figsize=(7, 4.5))
    # Load the Cp data from the output file
    data = np.loadtxt(datadir / f"Cp_{aoa}deg.txt", skiprows=3)  # Skip the header lines
    x = data[:, 0]  # x
    cp = data[:, 2] # Cp

    LE = np.argmin(x)  # Index of the leading edge
    ax.plot(x[:LE + 1], cp[:LE + 1], color='b', ls="-", label=f"Upper Surface")
    ax.plot(x[LE:], cp[LE:], color='r', ls="-", label=f"Lower Surface")
    ax.hlines(0, 0, 1, color = 'k', ls='--', lw=0.4)
    ax.invert_yaxis()
    ax.set_xlabel('x')
    ax.set_ylabel('Cp')
    ax.set_title(f'Cp Distribution for NACA {AIRFOIL}, inviscid, $\\alpha$ = {aoa} deg')
    ax.grid(alpha=0.5)
    ax.legend()

    plt.tight_layout()
    fig.savefig(plotdir / f"Cp_{aoa}deg.png", dpi=300, bbox_inches='tight')