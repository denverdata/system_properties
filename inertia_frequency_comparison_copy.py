#!/usr/bin/env python
"""
Laboratory Notebook: Inertia and Frequency Comparison Study

This script compares the relationship between inertia and various frequency/velocity properties
for three reference systems and their variants with radii relative to the Schwarzschild radius.

For each reference system, we compare:
1. A variant with radius at 4/3 of the Schwarzschild radius
2. The reference system with specified radius
3. A variant with radius at 1e5 times the Schwarzschild radius

Properties compared:
- Mass (m)
- Radius (r)
- Schwarzschild radius (Rs)
- Surface velocity from 1N·m torque (v)
- Rotational frequency from 1N·m torque (rf)
- Harmonic/vibrational frequency (hf)

The script also creates plots of inertia vs. each property for analysis.
"""

from uniform_sphere import UniformSphere
from decimal import Decimal
import constants
from tabulate import tabulate
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import pandas as pd
import os

# Create a plots directory if it doesn't exist
os.makedirs("plots", exist_ok=True)

# Define the reference systems with 8 digits of precision for scientific notation
reference_systems = [
    {"mass": "1.00000000e-30", "radius": str(constants.BOHR_RADIUS), "name": "Quantum-scale System (m=1e-30, r=Bohr radius)"},
    {"mass": "1.00000000e+03", "radius": "1.00000000e+01", "name": "Human-scale System (m=1e3, r=10m)"},
    {"mass": "1.00000000e+30", "radius": "1.00000000e+08", "name": "Cosmic-scale System (m=1e30, r=1e8m)"},
    {"mass": "1.00000000e-20", "radius": "1.00000000e-10", "name": "Small-scale System (m=1e-20, r=1e-10m)"}
]

def create_system_variants(mass, reference_radius):
    """
    Create four system variants for a given mass:
    1. 1/2 Dilation Radius Variant: r = 4/3 * Rs (Schwarzschild radius)
    2. Reference: r = reference_radius
    3. "0" Dilation Radius Variant: r = 1e5 * Rs
    4. Additional point: m = 1e20 kg, r = 1e10 m
    
    First creates the reference system, then extracts its calculated Schwarzschild radius
    to create the variant systems.
    
    Args:
        mass (str): Mass in kg as a string
        reference_radius (str): Reference radius in m as a string
    
    Returns:
        tuple: (variant1, reference, variant2, variant3) - four UniformSphere objects
    """
    # Convert to Decimal for precision
    mass_decimal = Decimal(mass)
    ref_radius_decimal = Decimal(reference_radius)
    
    # First create the reference system
    reference = UniformSphere(
        radius=ref_radius_decimal,
        mass=mass_decimal,
        name=f"Reference System"
    )
    
    # Get the Schwarzschild radius from the reference system's properties
    rs = reference._properties["schwarzschild_radius"]
    
    # Create the variant systems
    variant1 = UniformSphere(
        radius=Decimal('4') / Decimal('3') * rs,
        mass=mass_decimal,
        name=f"1/2 Dilation Radius Variant"
    )
    
    variant2 = UniformSphere(
        radius=Decimal('1e5') * rs,
        mass=mass_decimal,
        name=f"\"0\" Dilation Radius Variant"
    )
    
    # Create the fourth data point with m=1e20, r=1e10
    variant3 = UniformSphere(
        radius=Decimal('1.00000000e10'),
        mass=Decimal('1.00000000e20'),
        name="Additional Point"
    )
    
    return variant1, reference, variant2, variant3

def create_comparison_table(variant1, reference, variant2, variant3):
    """
    Create a comparison table between four system variants.
    
    Args:
        variant1, reference, variant2, variant3: UniformSphere objects
        
    Returns:
        tuple: (headers, rows) for tabulate
    """
    # Create table headers
    headers = ["Property", "1/2 Dilation Radius Variant", "Reference", "\"0\" Dilation Radius Variant", "Additional Point"]
    
    # Using tabulate's floatfmt parameter to force 8-digit scientific notation for all numbers
    float_format = ".8e"
    
    # Define rows with raw values, formatting will be handled by tabulate
    rows = [
        ["Mass (kg)", variant1.mass, reference.mass, variant2.mass, variant3.mass],
        ["Radius (m)", variant1.radius, reference.radius, variant2.radius, variant3.radius],
        ["Schwarzschild radius (m)", variant1._properties["schwarzschild_radius"],
                                    reference._properties["schwarzschild_radius"],
                                    variant2._properties["schwarzschild_radius"],
                                    variant3._properties["schwarzschild_radius"]],
        ["Surface velocity from 1N·m (m/s)", variant1._properties["v_from_1N"],
                                           reference._properties["v_from_1N"],
                                           variant2._properties["v_from_1N"],
                                           variant3._properties["v_from_1N"]],
        ["Rotational freq from 1N·m (Hz)", variant1._properties["f_from_1N"],
                                          reference._properties["f_from_1N"],
                                          variant2._properties["f_from_1N"],
                                          variant3._properties["f_from_1N"]],
        ["Harmonic frequency (Hz)", variant1._properties["vibrational_frequency"],
                                  reference._properties["vibrational_frequency"],
                                  variant2._properties["vibrational_frequency"],
                                  variant3._properties["vibrational_frequency"]]
    ]
    
    # Convert all numeric values to floats to ensure consistent formatting
    for i in range(1, len(rows)):
        for j in range(1, len(rows[i])):
            if isinstance(rows[i][j], Decimal):
                rows[i][j] = float(rows[i][j])
    
    return headers, rows

def plot_system_properties(variant1, reference, variant2, variant3, system_name):
    """
    This function is disabled as we only want combined plots.
    Individual system plots are no longer generated.
    """
    pass

def plot_combined_data(all_systems_data):
    """
    Create combined plots using data from all reference systems.
    
    Args:
        all_systems_data: List of dictionaries containing data for all systems
    """
    # Extract data for plotting
    all_inertias = []
    all_velocities = []
    all_rotational_freqs = []
    all_harmonic_freqs = []
    all_labels = []
    system_colors = ['blue', 'green', 'red', 'purple']
    variant_markers = ['o', 's', '^', 'd']  # 'd' for diamond marker
    
    for i, system_data in enumerate(all_systems_data):
        system_name = system_data['name']
        
        for j, variant in enumerate(['variant1', 'reference', 'variant2', 'variant3']):
            all_inertias.append(float(system_data[variant]._properties["moment_of_inertia"]))
            all_velocities.append(float(system_data[variant]._properties["v_from_1N"]))
            all_rotational_freqs.append(float(system_data[variant]._properties["f_from_1N"]))
            all_harmonic_freqs.append(float(system_data[variant]._properties["vibrational_frequency"]))
            
            # Create label
            if variant == 'variant1':
                variant_name = '1/2 Dilation Radius'
            elif variant == 'reference':
                variant_name = 'Ref'
            elif variant == 'variant2':
                variant_name = '"0" Dilation Radius'
            else:  # variant3
                variant_name = 'Additional Point'
            all_labels.append(f"{system_name.split('(')[0]} {variant_name}")
    
    # 1. Create combined Surface Velocity vs Inertia plot
    plt.figure(figsize=(12, 8))
    
    for i in range(len(all_inertias)):
        system_idx = i // 4
        variant_idx = i % 4
        plt.scatter(all_inertias[i], all_velocities[i],
                  color=system_colors[system_idx],
                  marker=variant_markers[variant_idx],
                  s=100)
    
    # Add 1e0, 1e0 reference point
    plt.scatter([1.0], [1.0], color='red', marker='x', s=100)
    plt.annotate("(1e0, 1e0)", xy=(1.0, 1.0), xytext=(1.2, 1.2),
                arrowprops=dict(arrowstyle="->", color='red'),
                bbox=dict(boxstyle="round,pad=0.3", fc="yellow", alpha=0.7))
    
    # Add legend
    legend_elements = []
    for i, system in enumerate(all_systems_data):
        for j, variant in enumerate(['1/2 Dilation Radius Variant', 'Reference', '"0" Dilation Radius Variant', 'Additional Point']):
            label = f"{system['name'].split('(')[0]} {variant}"
            legend_elements.append(plt.Line2D([0], [0], marker=variant_markers[j], color=system_colors[i],
                               markersize=10, linestyle='None', label=label))
    
    plt.legend(handles=legend_elements, loc='best')
    plt.xscale('log')
    plt.yscale('log')
    plt.xlabel('Moment of Inertia (kg·m²)')
    plt.ylabel('Surface Velocity from 1N·m (m/s)')
    plt.title('Combined Surface Velocity vs Inertia for All Systems')
    plt.grid(True, which="both", ls="--")
    plt.savefig('plots/combined_velocity.png')
    plt.close()
    
    # 2. Create a single combined plot for both Rotational and Harmonic Frequencies vs Inertia
    plt.figure(figsize=(12, 8))
    
    # Prepare data for plotting
    inertia_array = np.array(all_inertias)
    rot_freq_array = np.array(all_rotational_freqs)
    harm_freq_array = np.array(all_harmonic_freqs)
    
    # Get system indices for coloring by system type
    system_indices = np.array([i // 4 for i in range(len(all_inertias))])
    
    # Create DataFrame with appropriate columns for plotting
    df = pd.DataFrame({
        'inertia': all_inertias,
        'rot_freq': all_rotational_freqs,
        'harm_freq': all_harmonic_freqs,
        'system_type': system_indices
    })
    
    # Colors for the system types
    colors = ['blue', 'green', 'red', 'purple']
    
    # Reorganize data for each system type
    for i, sys_type in enumerate([0, 1, 2, 3]):
        # Filter data for this system type
        sys_data = df[df['system_type'] == sys_type]
        
        # Sort by inertia for proper line connections
        sys_data = sys_data.sort_values('inertia')
        
        # Plot rotational frequencies with blue line
        plt.plot(sys_data['inertia'], sys_data['rot_freq'], 'o-',
               color='blue', markersize=8, markerfacecolor='black', markeredgecolor='blue')
        
        # Plot harmonic frequencies with red line
        plt.plot(sys_data['inertia'], sys_data['harm_freq'], 'o-',
               color='red', markersize=8, markerfacecolor='black', markeredgecolor='red')
    
    # Add origin point with + marker
    plt.scatter([1.0], [1.0], color='black', marker='+', s=150)
    
    # Customize plot
    plt.xscale('log')
    plt.yscale('log')
    plt.xlabel('Moment of Inertia (kg·m²)')
    plt.ylabel('Frequency (Hz)')
    plt.title('Combined Rotational and Harmonic Frequencies vs Inertia')
    
    # Add legend manually since seaborn's regplot doesn't automatically add to legend
    legend_elements = [
        plt.Line2D([0], [0], color='blue', linestyle='-', label='Rotational Frequency'),
        plt.Line2D([0], [0], color='red', linestyle='-', label='Harmonic Frequency'),
        plt.Line2D([0], [0], color='black', marker='+', linestyle='None', label='Origin (1e0, 1e0)')
    ]
    plt.legend(handles=legend_elements)
    
    # Show the plot
    plt.tight_layout()
    plt.savefig('plots/combined_frequencies.png')
    plt.close()

def main():
    """Main function to run the experiment and display results"""
    print("\n" + "="*80)
    print("INERTIA AND FREQUENCY RELATIONSHIP COMPARISON")
    print("="*80 + "\n")
    
    # Collect data from all systems for combined plotting
    all_systems_data = []
    
    for system in reference_systems:
        print(f"\n\n{system['name']}")
        print("-" * 80)
        
        # Create the four variants
        variant1, reference, variant2, variant3 = create_system_variants(system['mass'], system['radius'])
        
        # Create and display the comparison table
        headers, rows = create_comparison_table(variant1, reference, variant2, variant3)
        print(tabulate(rows, headers=headers, tablefmt="grid", floatfmt=".8e"))
        
        # Plot individual system properties
        plot_system_properties(variant1, reference, variant2, variant3, system['name'])
        
        # Save system data for combined plotting
        all_systems_data.append({
            'name': system['name'],
            'variant1': variant1,
            'reference': reference,
            'variant2': variant2,
            'variant3': variant3
        })
        
        # Add some space between tables
        print("\n")
    
    # Create combined plots using data from all systems
    plot_combined_data(all_systems_data)
    print("Plots have been saved to the 'plots' directory.")

if __name__ == "__main__":
    main()