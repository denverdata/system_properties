#!/usr/bin/env python
"""
Laboratory Notebook: Inertia and Frequency Comparison Study (Data Preparation)

This script prepares data series that compare the relationship between inertia 
and various frequency/velocity properties for reference systems and their variants 
with radii relative to the Schwarzschild radius.

For each reference system, we compare:
1. A variant with radius at 4/3 of the Schwarzschild radius
2. The reference system with specified radius
3. A variant with radius at 1e5 times the Schwarzschild radius

Properties compared and exported to CSV:
- Mass (m)
- Radius (r)
- Schwarzschild radius (Rs)
- Surface velocity from 1N·m torque (v)
- Rotational frequency from 1N·m torque (rf)
- Harmonic/vibrational frequency (hf)
- Moment of inertia
- Gravitational time dilation

All data series are exported to CSV files in the ./data directory with timestamps
to prevent overwriting.
"""

from uniform_sphere import UniformSphere
from decimal import Decimal
import constants
from tabulate import tabulate
import pandas as pd
import os
import datetime

# Create a data directory if it doesn't exist
os.makedirs("data", exist_ok=True)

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
                                  variant3._properties["vibrational_frequency"]],
        ["Moment of inertia (kg·m²)", variant1._properties["moment_of_inertia"],
                                    reference._properties["moment_of_inertia"],
                                    variant2._properties["moment_of_inertia"],
                                    variant3._properties["moment_of_inertia"]],
        ["Gravitational time dilation", variant1._properties["gravitational_time_dilation"],
                                      reference._properties["gravitational_time_dilation"],
                                      variant2._properties["gravitational_time_dilation"],
                                      variant3._properties["gravitational_time_dilation"]]
    ]
    
    # Convert all numeric values to floats to ensure consistent formatting
    for i in range(1, len(rows)):
        for j in range(1, len(rows[i])):
            if isinstance(rows[i][j], Decimal):
                rows[i][j] = float(rows[i][j])
    
    return headers, rows

def export_data_to_csv(all_systems_data):
    """
    Export data from all reference systems to CSV files.
    
    Args:
        all_systems_data: List of dictionaries containing data for all systems
    """
    # Generate a single timestamp for all files in this export set
    # This ensures all files from the same run share the same timestamp for easy identification
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # Extract data for the three main data series used in the original plots
    inertia_vs_velocity_data = []
    inertia_vs_rotational_freq_data = []
    inertia_vs_harmonic_freq_data = []
    
    # System colors used in original plots for reference
    system_colors = ['blue', 'green', 'red', 'purple']
    variant_markers = ['o', 's', '^', 'd']
    
    for i, system_data in enumerate(all_systems_data):
        system_name = system_data['name']
        
        for j, variant in enumerate(['variant1', 'reference', 'variant2', 'variant3']):
            # Get variant name
            if variant == 'variant1':
                variant_name = '1/2 Dilation Radius'
            elif variant == 'reference':
                variant_name = 'Reference'
            elif variant == 'variant2':
                variant_name = '"0" Dilation Radius'
            else:  # variant3
                variant_name = 'Additional Point'
            
            # Extract the object
            variant_obj = system_data[variant]
            
            # Get the label (same as in original plot function)
            label = f"{system_name.split('(')[0].strip()} {variant_name}"
            
            # Create entries for each data series
            inertia = float(variant_obj._properties["moment_of_inertia"])
            
            # Series 1: Inertia vs Velocity
            inertia_vs_velocity_data.append({
                'system_name': system_name.split('(')[0].strip(),
                'variant_name': variant_name,
                'system_index': i,
                'variant_index': j,
                'moment_of_inertia': inertia,
                'surface_velocity': float(variant_obj._properties["v_from_1N"]),
                'label': label,
                'system_color': system_colors[i],
                'variant_marker': variant_markers[j]
            })
            
            # Series 2: Inertia vs Rotational Frequency
            inertia_vs_rotational_freq_data.append({
                'system_name': system_name.split('(')[0].strip(),
                'variant_name': variant_name,
                'system_index': i,
                'variant_index': j,
                'moment_of_inertia': inertia,
                'rotational_frequency': float(variant_obj._properties["f_from_1N"]),
                'label': label,
                'system_color': system_colors[i],
                'variant_marker': variant_markers[j]
            })
            
            # Series 3: Inertia vs Harmonic Frequency
            inertia_vs_harmonic_freq_data.append({
                'system_name': system_name.split('(')[0].strip(),
                'variant_name': variant_name,
                'system_index': i,
                'variant_index': j,
                'moment_of_inertia': inertia,
                'harmonic_frequency': float(variant_obj._properties["vibrational_frequency"]),
                'label': label,
                'system_color': system_colors[i],
                'variant_marker': variant_markers[j]
            })
    
    # Create DataFrames for each series
    df_velocity = pd.DataFrame(inertia_vs_velocity_data)
    df_rotational = pd.DataFrame(inertia_vs_rotational_freq_data)
    df_harmonic = pd.DataFrame(inertia_vs_harmonic_freq_data)
    
    # Export to CSV files with descriptive names and consistent timestamp
    # Format: data/set_TIMESTAMP_dataset-name.csv to clearly show these files are part of the same set
    velocity_filename = f"data/set_{timestamp}_velocity.csv"
    rotational_filename = f"data/set_{timestamp}_rotational_freq.csv"
    harmonic_filename = f"data/set_{timestamp}_harmonic_freq.csv"
    
    df_velocity.to_csv(velocity_filename, index=False)
    df_rotational.to_csv(rotational_filename, index=False)
    df_harmonic.to_csv(harmonic_filename, index=False)
    
    print(f"\nData series exported to set_{timestamp}:")
    print(f"1. {velocity_filename}")
    print(f"2. {rotational_filename}")
    print(f"3. {harmonic_filename}")
    
    return velocity_filename, rotational_filename, harmonic_filename

def main():
    """Main function to prepare the data and export to CSV"""
    print("\n" + "="*80)
    print("INERTIA AND FREQUENCY RELATIONSHIP DATA PREPARATION")
    print("="*80 + "\n")
    
    # Collect data from all systems for export
    all_systems_data = []
    
    for system in reference_systems:
        print(f"\n\n{system['name']}")
        print("-" * 80)
        
        # Create the four variants
        variant1, reference, variant2, variant3 = create_system_variants(system['mass'], system['radius'])
        
        # Create and display the comparison table
        headers, rows = create_comparison_table(variant1, reference, variant2, variant3)
        print(tabulate(rows, headers=headers, tablefmt="grid", floatfmt=".8e"))
        
        # Save system data for export
        all_systems_data.append({
            'name': system['name'],
            'variant1': variant1,
            'reference': reference,
            'variant2': variant2,
            'variant3': variant3
        })
        
        # Add some space between tables
        print("\n")
    
    # Export data to CSV files
    velocity_file, rotational_file, harmonic_file = export_data_to_csv(all_systems_data)
    print(f"Data preparation complete. All data series have been exported to CSV files.")

if __name__ == "__main__":
    main()