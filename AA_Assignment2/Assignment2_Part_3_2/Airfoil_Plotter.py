"""
Plot airfoil cross-sections, pressure distributions, Mach number distributions, and drag divergence curves.
PLOT-1 This tool shall allow the user to choose between plotting the airfoil cross-sections,
pressure distributions, Mach number distributoins, and drag divergence curves.
PLOT-2 This tool shall allow the user to choose between plotting the data for one airfoil or both.
PLOT-3 This tool shall save 

"""

import matplotlib.pyplot as plt
from matplotlib.sankey import Sankey
import numpy as np
from pathlib import Path


def airfoilCross(data_dir, airfoil):
    coords = np.loadtxt(data_dir / f"blade.{airfoil}", skiprows=2)

    n_upper = 84 - 2  # At line 84
    upper_surface = coords[:n_upper]
    lower_surface = coords[n_upper:]

    x_u, y_u = upper_surface[::-1].T
    x_l, y_l = lower_surface.T
    return x_u, y_u, x_l, y_l

def extractDistribution(data_dir, airfoil, mode, MACHin):
    sim_dir = Path(f"{airfoil}_M{MACHin}")
    data_file = Path(data_dir / sim_dir / f"bl.{airfoil}M{MACHin}")  # TODO: Create array with MACHin (030, 054, 070, 072, 073)

    blocks, cur = [], []
    with open(data_file) as f:
        next(f)
        for line in f:
            if line.strip():
                cur.append([float(v) for v in line.split()])
            elif cur:
                blocks.append(np.array(cur)); cur = []

        if cur:
            blocks.append(np.array(cur))

    upper_data, lower_data, _ = blocks[0], blocks[1], blocks[2]
    x_u, Cp_u, M_u = upper_data[:, 0], upper_data[:, 3], upper_data[:, 10]
    x_l, Cp_l, M_l = lower_data[:, 0], lower_data[:, 3], lower_data[:, 10]

    if mode == 'pressure':
        return x_u, x_l, Cp_u, Cp_l 
    elif mode == 'mach':
        return x_u, x_l, M_u, M_l

def dragDivergence(data_dir, airfoil):
    polar = np.loadtxt(data_dir / f"polar.{airfoil}", skiprows = 13)
    Cd, M = polar[:, 2], polar[:, 7]
    return Cd, M

#----------------------------------------------------------------------------------
#--------------------------FUNCTIONS ABOVE/CODE BELOW------------------------------
#----------------------------------------------------------------------------------

mode = 'mach'  #  Plotting Choices: cross-section, pressure, mach, and drag
airfoils_vectors = [['4412'], ['rae'], ['4412', 'rae']]  # Available airfoil for this task
airfoil_choice = 2  # 0 - NACA4412, 1 - RAE2822, 2 - Both Airfoils
airfoils = airfoils_vectors[airfoil_choice]
colors_vectors = [['r'], ['g'], ['r', 'g']]
colors = colors_vectors[airfoil_choice]
MACH_in = ['030', '054', '072']



    # TODO Implement cross-section plotter. This searches the blade.XXXX files in Part_3_2_4
    
# 1. Cross section plotter
if mode == 'cross-section':
    data_dir = Path('Blade_Files_Part_3_2')
    plot_dir = Path('Airfoil_Geometry_Part_3_2')
    fig, ax = plt.subplots(figsize=(12, 8))
    for airfoil, color in zip(airfoils, colors):
        x_u, y_u, x_l, y_l = airfoilCross(data_dir, airfoil)
        
        if airfoil == '4412':
            label = 'NACA 4412'
        elif airfoil == 'rae':
            label = 'RAE 2822'
        # Plot cross_section
        ax.plot(x_u, y_u, label=label, color=color)
        ax.plot(x_l, y_l, color=color)

    # Plot Settings
    ax.set_title('Airfoil Cross Sections')
    ax.set_xlim(0, 1)
    ax.set_ylim(-0.15, 0.15)
    ax.set_xlabel('x [m]')
    ax.set_ylabel('y [m]')
    ax.grid(alpha=0.25)
    ax.legend()
    
    plt.tight_layout()
    fig.savefig(plot_dir / f"Airfoil_Cross_Sections", dpi=300, bbox_inches='tight')


# 2. Pressure distribution plotter
elif mode == 'pressure':
    data_dir = Path('MSES_OUTPUT_Part_3_2')
    plot_dir = Path('CP_Plots_Part_3_2')
    
    for MACH in MACH_in:
        fig, ax = plt.subplots(figsize=(12, 8))
        for airfoil, color in zip(airfoils, colors):
            x_u, x_l, Cp_u, Cp_l = extractDistribution(data_dir, airfoil, mode, MACH)

            # Plot pressure distribution
            ax.plot(x_u, Cp_u, color=color)
            ax.plot(x_l, Cp_l, color=color)

        # Plot Settings
        ax.set_title(f'Pressure Distribution along Airfoils')
        ax.set_xlabel('x [-]')
        ax.set_ylabel('Cp [-]')
        ax.set_xlim(0, 1)
        ax.hlines(0, 0, 1, color = 'k', ls='--', lw=1.0)
        ax.invert_yaxis()
        ax.grid(alpha=0.25)
        ax.legend()
        
        plt.tight_layout()
        fig.savefig(plot_dir / f"Pressure_Distribution_M{MACH}", dpi=300, bbox_inches='tight')

    
# 3. Mach number plotter
elif mode == 'mach':
    data_dir = Path('MSES_OUTPUT_Part_3_2')
    plot_dir = Path('MACH_Plots_3_2')

    for MACH in MACH_in:
        fig, ax = plt.subplots(figsize=(12, 8))
        for airfoil, color in zip(airfoils, colors):
            x_u, x_l, M_u, M_l = extractDistribution(data_dir, airfoil, mode, MACH)

            # Plot pressure distribution
            ax.plot(x_u, M_u, color=color)
            ax.plot(x_l, M_l, color=color)

        # Plot Settings
        ax.set_title(f'Mach Number Distribution along Airfoils')
        ax.set_xlabel('x [-]')
        ax.set_ylabel('M [-]')
        ax.set_xlim(0, 1)
        ax.grid(alpha=0.25)
        ax.legend()
        
        plt.tight_layout()
        fig.savefig(plot_dir / f"Mach_Number_Distribution_M{MACH}", dpi=300, bbox_inches='tight')


# 4. Drag divergence plotter
elif mode == 'drag':
    data_dir = Path('POLAR_FILES')
    plot_dir = Path('Drag_Divergence_Part_3_2')
    fig, ax = plt.subplots(figsize=(12, 8))

    for airfoil, color in zip(airfoils, colors):
        Cd, M = dragDivergence(data_dir, airfoil)
        if airfoil == '4412':
            label = 'NACA 4412'
        elif airfoil == 'rae':
            label = 'RAE 2822'
        
        # Plot cross_section
        ax.plot(M, Cd, label=label, color=color)

        # Plot Settings
        ax.set_title('Drag Divergence Curve')
        ax.set_xlim(0.3, 0.75)
        ax.set_xlabel('Mach Number, $M$ [-]')
        ax.set_ylabel('Drag Coefficient, $C_d$ [-]')
        ax.grid(alpha=0.25)
        ax.legend()
        
        plt.tight_layout()
        fig.savefig(plot_dir / f"Drag_Divergence", dpi=300, bbox_inches='tight')

