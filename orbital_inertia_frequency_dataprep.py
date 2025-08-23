#!/usr/bin/env python
"""
Laboratory Notebook: Orbital Systems Inertia and Frequency Comparison Study (Data Preparation)

This script prepares data series that compare the relationship between inertia 
and various frequency/velocity properties for reference orbital systems and their variants 
with orbital radii relative to the Schwarzschild radius.

Three orbital systems are analyzed:
1. Cosmic System: Sun-Earth like system
2. Quantum System: Hydrogen atom like system

For each reference system, we compare variants with different orbital radii:
1. Cosmic System:
   - Low point: r = 4/3 * Rs (Schwarzschild radius)
   - Reference: Earth's orbital radius
   - High point: r = 4e5 * Rs

2. Quantum System:
   - Low point: Bohr radius
   - Medium point: r = 4e5 * Rs
   - High point: r = 4e10 * Rs

Properties compared and exported to CSV:
- Masses (m1, m2)
- Radii (r1, r2, orbital radius)
- Schwarzschild radius (Rs)
- Surface velocity from 1N·m torque (v)
- Rotational frequency from 1N·m torque (rf)
- Harmonic/vibrational frequency (hf)
- Moment of inertia
- Gravitational time dilation

All data series are exported to CSV files in the ./data directory with timestamps
to prevent overwriting.
"""

from orbital_system import UniformOrbitalSystem
from decimal import Decimal
import constants
from tabulate import tabulate
import pandas as pd
import os
import datetime

# Create a data directory if it doesn't exist
os.makedirs("data", exist_ok=True)

# Constants for cosmic system
SUN_MASS = Decimal('1.989e30')  # kg
SUN_RADIUS = Decimal('6.957e8')  # m
EARTH_MASS = Decimal('5.972e24')  # kg
EARTH_RADIUS = Decimal('6.371e6')  # m
EARTH_ORBIT_RADIUS = Decimal('1.496e11')  # m (1 AU)

# Constants for quantum system
PROTON_MASS = Decimal('1.6726e-27')  # kg
PROTON_RADIUS = Decimal('8.4e-16')  # m
ELECTRON_MASS = Decimal('9.1094e-31')  # kg
ELECTRON_RADIUS = Decimal('2.8179e-15')  # m
# Bohr radius from constants.py

# Define the reference orbital systems with 8 digits of precision for scientific notation
reference_systems = [
    {
        "m1": "1.9890000e+30",  # Sun mass
        "r1": "6.9570000e+08",  # Sun radius
        "m2": "5.9720000e+24",  # Earth mass
        "r2": "6.3710000e+06",  # Earth radius
        "r_o": "1.4960000e+11",  # Earth orbital radius (1 AU)
        "name": "Cosmic System (Sun-Earth)"
    },
    {
        "m1": "1.6726000e-27",  # Proton mass
        "r1": "8.4000000e-16",  # Proton radius
        "m2": "9.1094000e-31",  # Electron mass
        "r2": "2.8179000e-15",  # Electron radius
        "r_o": str(constants.BOHR_RADIUS),  # Bohr radius
        "name": "Quantum System (Hydrogen atom)"
    }
]

def create_system_variants(m1, r1, m2, r2, reference_radius, system_type):
    """
    Create orbital system variants with different orbital radii.
    
    Args:
        m1 (str): Mass of central body in kg as a string
        r1 (str): Radius of central body in m as a string
        m2 (str): Mass of orbiting body in kg as a string
        r2 (str): Radius of orbiting body in m as a string
        reference_radius (str): Reference orbital radius in m as a string
        system_type (str): "cosmic" or "quantum"
    
    Returns:
        tuple: (variant1, reference, variant2, variant3) - four UniformOrbitalSystem objects
    """
    # Convert to Decimal for precision
    m1_decimal = Decimal(m1)
    r1_decimal = Decimal(r1)
    m2_decimal = Decimal(m2)
    r2_decimal = Decimal(r2)
    ref_radius_decimal = Decimal(reference_radius)
    
    # Create the reference system
    reference = UniformOrbitalSystem(
        m1=m1_decimal,
        r1=r1_decimal,
        m2=m2_decimal,
        r2=r2_decimal,
        r_o=ref_radius_decimal,
        name=f"Reference System"
    )
    
    # Get the Schwarzschild radius from the reference system's properties
    rs = reference._properties["schwarzschild_radius"]
    
    # Create the variant systems based on system type
    if system_type == "cosmic":
        # Cosmic System: Low (4/3 Rs), Reference, High (4e5 Rs)
        variant1 = UniformOrbitalSystem(
            m1=m1_decimal,
            r1=r1_decimal,
            m2=m2_decimal,
            r2=r2_decimal,
            r_o=Decimal('4') / Decimal('3') * rs,
            name=f"Low Orbital Radius Variant (4/3 Rs)"
        )
        
        variant2 = UniformOrbitalSystem(
            m1=m1_decimal,
            r1=r1_decimal,
            m2=m2_decimal,
            r2=r2_decimal,
            r_o=Decimal('4e5') * rs,
            name=f"High Orbital Radius Variant (4e5 Rs)"
        )
        
        # Use the reference as the third variant to maintain the pattern
        variant3 = reference
        
    elif system_type == "quantum":
        # Quantum System: Low (Bohr radius), Medium (4e5 Rs), High (4e10 Rs)
        # Variant1 is already at Bohr radius (reference)
        variant1 = reference
        
        variant2 = UniformOrbitalSystem(
            m1=m1_decimal,
            r1=r1_decimal,
            m2=m2_decimal,
            r2=r2_decimal,
            r_o=Decimal('4e5') * rs,
            name=f"Medium Orbital Radius Variant (4e5 Rs)"
        )
        
        variant3 = UniformOrbitalSystem(
            m1=m1_decimal,
            r1=r1_decimal,
            m2=m2_decimal,
            r2=r2_decimal,
            r_o=Decimal('4e10') * rs,
            name=f"High Orbital Radius Variant (4e10 Rs)"
        )
    
    return variant1, reference, variant2, variant3

def create_comparison_table(variant1, reference, variant2, variant3, system_type):
    """
    Create a comparison table between four system variants.
    
    Args:
        variant1, reference, variant2, variant3: UniformOrbitalSystem objects
        system_type (str): "cosmic" or "quantum"
        
    Returns:
        tuple: (headers, rows) for tabulate
    """
    # Create table headers based on system type
    if system_type == "cosmic":
        headers = ["Property", "Low Orbital Radius (4/3 Rs)", "Reference", "High Orbital Radius (4e5 Rs)", "Reference (duplicate)"]
    else:  # quantum
        headers = ["Property", "Low Orbital Radius (Bohr)", "Reference (duplicate)", "Medium Orbital Radius (4e5 Rs)", "High Orbital Radius (4e10 Rs)"]
    
    # Using tabulate's floatfmt parameter to force 8-digit scientific notation for all numbers
    float_format = ".8e"
    
    # Define rows with raw values, formatting will be handled by tabulate
    rows = [
        ["Central Body Mass (kg)", variant1.m1, reference.m1, variant2.m1, variant3.m1],
        ["Central Body Radius (m)", variant1.r1, reference.r1, variant2.r1, variant3.r1],
        ["Orbiting Body Mass (kg)", variant1.m2, reference.m2, variant2.m2, variant3.m2],
        ["Orbiting Body Radius (m)", variant1.r2, reference.r2, variant2.r2, variant3.r2],
        ["Orbital Radius (m)", variant1.r_o, reference.r_o, variant2.r_o, variant3.r_o],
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
        ["Orbital frequency (Hz)", variant1._properties["orbital_frequency"],
                                  reference._properties["orbital_frequency"],
                                  variant2._properties["orbital_frequency"],
                                  variant3._properties["orbital_frequency"]],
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
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # Extract data for the four main data series used in the original plots
    inertia_vs_velocity_data = []
    inertia_vs_rotational_freq_data = []
    inertia_vs_harmonic_freq_data = []
    inertia_vs_orbital_freq_data = []
    
    # System colors used in original plots for reference
    system_colors = ['blue', 'green', 'red', 'purple']
    variant_markers = ['o', 's', '^', 'd']
    
    for i, system_data in enumerate(all_systems_data):
        system_name = system_data['name']
        system_type = "cosmic" if "Cosmic" in system_name else "quantum"
        
        for j, variant in enumerate(['variant1', 'reference', 'variant2', 'variant3']):
            # Skip if variant3 is the same as reference (in cosmic system)
            if variant == 'variant3' and system_type == "cosmic":
                continue
                
            # Get variant name based on system type
            if system_type == "cosmic":
                if variant == 'variant1':
                    variant_name = 'Low Orbital Radius'
                elif variant == 'reference':
                    variant_name = 'Reference'
                else:  # variant2
                    variant_name = 'High Orbital Radius'
            else:  # quantum
                if variant == 'variant1' or variant == 'reference':
                    variant_name = 'Low Orbital Radius'
                elif variant == 'variant2':
                    variant_name = 'Medium Orbital Radius'
                else:  # variant3
                    variant_name = 'High Orbital Radius'
            
            # Extract the object
            variant_obj = system_data[variant]
            
            # Skip duplicate references
            if (system_type == "cosmic" and variant == 'variant3') or \
               (system_type == "quantum" and variant == 'reference'):
                continue
            
            # Get the label
            label = f"{system_name.split('(')[0].strip()} {variant_name}"
            
            # Create entries for each data series
            inertia = float(variant_obj._properties["moment_of_inertia"])
            
            # Series 1: Inertia vs Velocity
            inertia_vs_velocity_data.append({
                'system_name': system_name.split('(')[0].strip(),
                'variant_name': variant_name,
                'system_index': i,
                'variant_index': j if j < 3 else 2,  # Ensure index stays within 0-2
                'moment_of_inertia': inertia,
                'surface_velocity': float(variant_obj._properties["v_from_1N"]),
                'label': label,
                'system_color': system_colors[i],
                'variant_marker': variant_markers[j if j < 3 else 2]
            })
            
            # Series 2: Inertia vs Rotational Frequency
            inertia_vs_rotational_freq_data.append({
                'system_name': system_name.split('(')[0].strip(),
                'variant_name': variant_name,
                'system_index': i,
                'variant_index': j if j < 3 else 2,
                'moment_of_inertia': inertia,
                'rotational_frequency': float(variant_obj._properties["f_from_1N"]),
                'label': label,
                'system_color': system_colors[i],
                'variant_marker': variant_markers[j if j < 3 else 2]
            })
            
            # Series 3: Inertia vs Harmonic Frequency
            inertia_vs_harmonic_freq_data.append({
                'system_name': system_name.split('(')[0].strip(),
                'variant_name': variant_name,
                'system_index': i,
                'variant_index': j if j < 3 else 2,
                'moment_of_inertia': inertia,
                'harmonic_frequency': float(variant_obj._properties["vibrational_frequency"]),
                'label': label,
                'system_color': system_colors[i],
                'variant_marker': variant_markers[j if j < 3 else 2]
            })
            
            # Series 4: Inertia vs Orbital Frequency
            inertia_vs_orbital_freq_data.append({
                'system_name': system_name.split('(')[0].strip(),
                'variant_name': variant_name,
                'system_index': i,
                'variant_index': j if j < 3 else 2,
                'moment_of_inertia': inertia,
                'orbital_frequency': float(variant_obj._properties["orbital_frequency"]),
                'label': label,
                'system_color': system_colors[i],
                'variant_marker': variant_markers[j if j < 3 else 2]
            })
    
    # Create DataFrames for each series
    df_velocity = pd.DataFrame(inertia_vs_velocity_data)
    df_rotational = pd.DataFrame(inertia_vs_rotational_freq_data)
    df_harmonic = pd.DataFrame(inertia_vs_harmonic_freq_data)
    df_orbital = pd.DataFrame(inertia_vs_orbital_freq_data)
    
    # Export to CSV files with descriptive names and consistent timestamp
    velocity_filename = f"data/set_{timestamp}_orbital_velocity.csv"
    rotational_filename = f"data/set_{timestamp}_orbital_rotational_freq.csv"
    harmonic_filename = f"data/set_{timestamp}_orbital_harmonic_freq.csv"
    orbital_filename = f"data/set_{timestamp}_orbital_frequency.csv"
    
    df_velocity.to_csv(velocity_filename, index=False)
    df_rotational.to_csv(rotational_filename, index=False)
    df_harmonic.to_csv(harmonic_filename, index=False)
    df_orbital.to_csv(orbital_filename, index=False)
    
    print(f"\nData series exported to set_{timestamp}:")
    print(f"1. {velocity_filename}")
    print(f"2. {rotational_filename}")
    print(f"3. {harmonic_filename}")
    print(f"4. {orbital_filename}")
    
    return velocity_filename, rotational_filename, harmonic_filename, orbital_filename

def main():
    """Main function to prepare the data and export to CSV"""
    print("\n" + "="*80)
    print("ORBITAL SYSTEMS INERTIA AND FREQUENCY RELATIONSHIP DATA PREPARATION")
    print("="*80 + "\n")
    
    # Collect data from all systems for export
    all_systems_data = []
    
    for system in reference_systems:
        print(f"\n\n{system['name']}")
        print("-" * 80)
        
        # Determine system type
        system_type = "cosmic" if "Cosmic" in system['name'] else "quantum"
        
        # Create the variants based on system type
        variant1, reference, variant2, variant3 = create_system_variants(
            system['m1'], system['r1'], system['m2'], system['r2'], system['r_o'], system_type
        )
        
        # Create and display the comparison table
        headers, rows = create_comparison_table(variant1, reference, variant2, variant3, system_type)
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
    velocity_file, rotational_file, harmonic_file, orbital_file = export_data_to_csv(all_systems_data)
    print(f"Data preparation complete. All data series have been exported to CSV files.")

if __name__ == "__main__":
    main()