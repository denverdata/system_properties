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
import os

# Create a plots directory if it doesn't exist
os.makedirs("plots", exist_ok=True)

# Define the reference systems
reference_systems = [
    {"mass": "1e-30", "radius": str(constants.BOHR_RADIUS), "name": "High Precision System (m=1e-30, r=Bohr radius)"},
    {"mass": "1e3", "radius": "10", "name": "Medium Mass System (m=1e3, r=10m)"},
    {"mass": "1e30", "radius": "1e8", "name": "High Mass System (m=1e30, r=1e8m)"}
]

def create_system_variants(mass, reference_radius):
    """
    Create three system variants for a given mass:
    1. Variant 1: r = 4/3 * Rs (Schwarzschild radius)
    2. Reference: r = reference_radius
    3. Variant 2: r = 1e5 * Rs
    
    First creates the reference system, then extracts its calculated Schwarzschild radius
    to create the variant systems.
    
    Args:
        mass (str): Mass in kg as a string
        reference_radius (str): Reference radius in m as a string
    
    Returns:
        tuple: (variant1, reference, variant2) - three UniformSphere objects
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
    
    # Create the two variant systems using the same Schwarzschild radius
    variant1 = UniformSphere(
        radius=Decimal('4') / Decimal('3') * rs,
        mass=mass_decimal,
        name=f"Variant 1 (4/3 Rs)"
    )
    
    variant2 = UniformSphere(
        radius=Decimal('1e5') * rs,
        mass=mass_decimal,
        name=f"Variant 2 (1e5 Rs)"
    )
    
    return variant1, reference, variant2

def format_value(value):
    """Format a value for tabular display"""
    if isinstance(value, Decimal):
        return f"{value:.8e}"
    return str(value)

def create_comparison_table(variant1, reference, variant2):
    """
    Create a comparison table between three system variants.
    
    Args:
        variant1, reference, variant2: UniformSphere objects
        
    Returns:
        tuple: (headers, rows) for tabulate
    """
    # Create table headers
    headers = ["Property", "Variant 1 (4/3 Rs)", "Reference", "Variant 2 (1e5 Rs)"]
    
    # Define rows with properties to display
    rows = [
        ["Mass (kg)", format_value(variant1.mass), format_value(reference.mass), format_value(variant2.mass)],
        ["Radius (m)", format_value(variant1.radius), format_value(reference.radius), format_value(variant2.radius)],
        ["Schwarzschild radius (m)", format_value(variant1._properties["schwarzschild_radius"]),
                                    format_value(reference._properties["schwarzschild_radius"]),
                                    format_value(variant2._properties["schwarzschild_radius"])],
        ["Surface velocity from 1N·m (m/s)", format_value(variant1._properties["v_from_1N"]),
                                           format_value(reference._properties["v_from_1N"]),
                                           format_value(variant2._properties["v_from_1N"])],
        ["Rotational freq from 1N·m (Hz)", format_value(variant1._properties["f_from_1N"]),
                                          format_value(reference._properties["f_from_1N"]),
                                          format_value(variant2._properties["f_from_1N"])],
        ["Harmonic frequency (Hz)", format_value(variant1._properties["vibrational_frequency"]),
                                  format_value(reference._properties["vibrational_frequency"]),
                                  format_value(variant2._properties["vibrational_frequency"])]
    ]
    
    return headers, rows

def plot_system_properties(variant1, reference, variant2, system_name):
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
    system_colors = ['blue', 'green', 'red']
    variant_markers = ['o', 's', '^']
    
    for i, system_data in enumerate(all_systems_data):
        system_name = system_data['name']
        
        for j, variant in enumerate(['variant1', 'reference', 'variant2']):
            all_inertias.append(float(system_data[variant]._properties["moment_of_inertia"]))
            all_velocities.append(float(system_data[variant]._properties["v_from_1N"]))
            all_rotational_freqs.append(float(system_data[variant]._properties["f_from_1N"]))
            all_harmonic_freqs.append(float(system_data[variant]._properties["vibrational_frequency"]))
            
            # Create label
            variant_name = 'Var1' if variant == 'variant1' else ('Ref' if variant == 'reference' else 'Var2')
            all_labels.append(f"{system_name.split('(')[0]} {variant_name}")
    
    # 1. Create combined Surface Velocity vs Inertia plot
    plt.figure(figsize=(12, 8))
    
    for i in range(len(all_inertias)):
        system_idx = i // 3
        variant_idx = i % 3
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
        for j, variant in enumerate(['Variant 1', 'Reference', 'Variant 2']):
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
    
    # Plot both frequency types with different markers
    for i in range(len(all_inertias)):
        system_idx = i // 3
        variant_idx = i % 3
        
        # Rotational frequency (using variant markers)
        plt.scatter(all_inertias[i], all_rotational_freqs[i],
                  color=system_colors[system_idx],
                  marker=variant_markers[variant_idx],
                  s=100,
                  edgecolor='black',
                  label=f"Rot. {all_labels[i]}" if i < 9 else "")
        
        # Harmonic frequency (using diamond marker)
        plt.scatter(all_inertias[i], all_harmonic_freqs[i],
                  color=system_colors[system_idx],
                  marker='D',  # Diamond marker for harmonic frequency
                  s=100,
                  edgecolor='white',
                  label=f"Harm. {all_labels[i]}" if i < 9 else "")
    
    # Add 1e0, 1e0 reference point
    plt.scatter([1.0], [1.0], color='red', marker='x', s=100)
    plt.annotate("(1e0, 1e0)", xy=(1.0, 1.0), xytext=(1.2, 1.2),
                arrowprops=dict(arrowstyle="->", color='red'),
                bbox=dict(boxstyle="round,pad=0.3", fc="yellow", alpha=0.7))
    
    # Add legend for systems and variants
    legend_elements = []
    for i, system in enumerate(all_systems_data):
        for j, variant in enumerate(['Variant 1', 'Reference', 'Variant 2']):
            label = f"{system['name'].split('(')[0]} {variant}"
            # System variant for rotational frequency
            legend_elements.append(plt.Line2D([0], [0], marker=variant_markers[j], color=system_colors[i],
                              markersize=10, linestyle='None', label=label))
    
    # Add frequency type indicators to legend
    legend_elements.append(plt.Line2D([0], [0], marker='o', color='gray', markersize=10,
                         linestyle='None', label='Rotational Frequency'))
    legend_elements.append(plt.Line2D([0], [0], marker='D', color='gray', markersize=10,
                         linestyle='None', label='Harmonic Frequency'))
    
    plt.legend(handles=legend_elements, loc='best')
    plt.xscale('log')
    plt.yscale('log')
    plt.xlabel('Moment of Inertia (kg·m²)')
    plt.ylabel('Frequency (Hz)')
    plt.title('Combined Rotational and Harmonic Frequencies vs Inertia for All Systems')
    plt.grid(True, which="both", ls="--")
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
        
        # Create the three variants
        variant1, reference, variant2 = create_system_variants(system['mass'], system['radius'])
        
        # Create and display the comparison table
        headers, rows = create_comparison_table(variant1, reference, variant2)
        print(tabulate(rows, headers=headers, tablefmt="grid"))
        
        # Plot individual system properties
        plot_system_properties(variant1, reference, variant2, system['name'])
        
        # Save system data for combined plotting
        all_systems_data.append({
            'name': system['name'],
            'variant1': variant1,
            'reference': reference,
            'variant2': variant2
        })
        
        # Add some space between tables
        print("\n")
    
    # Create combined plots using data from all systems
    plot_combined_data(all_systems_data)
    print("Plots have been saved to the 'plots' directory.")

if __name__ == "__main__":
    main()