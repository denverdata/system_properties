#!/usr/bin/env python
"""
Inertia Frequency Plotter

This script creates identical plots to those in inertia_frequency_comparison.py,
but using pre-generated data from inertia_frequency_comparison_dataprep.py instead
of calculating the values.

Two plots are created:
1. Combined Surface Velocity vs Inertia plot
2. Combined Rotational and Harmonic Frequencies vs Inertia plot

Usage:
  python inertia_frequency_plotter.py --velocity_file path/to/velocity.csv 
                                      --rotational_file path/to/rotational_freq.csv 
                                      --harmonic_file path/to/harmonic_freq.csv

Or with positional arguments:
  python inertia_frequency_plotter.py path/to/velocity.csv path/to/rotational_freq.csv path/to/harmonic_freq.csv
"""

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import os
import argparse
from datetime import datetime

# Create a plots directory if it doesn't exist
os.makedirs("plots", exist_ok=True)

def parse_arguments():
    """Parse command line arguments for input CSV files"""
    parser = argparse.ArgumentParser(description='Create plots from pre-generated data files')
    
    # Allow both positional and named arguments
    parser.add_argument('files', nargs='*', help='Data files in order: velocity, rotational_freq, harmonic_freq')
    parser.add_argument('--velocity_file', help='Path to velocity data CSV file')
    parser.add_argument('--rotational_file', help='Path to rotational frequency data CSV file')
    parser.add_argument('--harmonic_file', help='Path to harmonic frequency data CSV file')
    
    args = parser.parse_args()
    
    # Process arguments
    velocity_file = args.velocity_file
    rotational_file = args.rotational_file
    harmonic_file = args.harmonic_file
    
    # If positional arguments are provided, use them
    if args.files and len(args.files) >= 3:
        velocity_file = args.files[0]
        rotational_file = args.files[1]
        harmonic_file = args.files[2]
    
    # Validate that we have all required files
    if not all([velocity_file, rotational_file, harmonic_file]):
        parser.error("All three data files must be provided")
    
    return velocity_file, rotational_file, harmonic_file

def plot_combined_velocity(velocity_df):
    """
    Create combined surface velocity vs inertia plot exactly as in the original script
    
    Args:
        velocity_df: DataFrame containing velocity data
    """
    plt.figure(figsize=(12, 8))
    
    # Define the marker and color mappings
    system_colors = ['blue', 'green', 'red', 'purple']
    variant_markers = ['o', 's', '^', 'd']
    
    # Plot each data point
    for _, row in velocity_df.iterrows():
        system_idx = int(row['system_index'])
        variant_idx = int(row['variant_index'])
        
        plt.scatter(
            row['moment_of_inertia'], 
            row['surface_velocity'],
            color=system_colors[system_idx],
            marker=variant_markers[variant_idx],
            s=100
        )
    
    # Add 1e0, 1e0 reference point
    plt.scatter([1.0], [1.0], color='red', marker='x', s=100)
    plt.annotate("(1e0, 1e0)", xy=(1.0, 1.0), xytext=(1.2, 1.2),
                arrowprops=dict(arrowstyle="->", color='red'),
                bbox=dict(boxstyle="round,pad=0.3", fc="yellow", alpha=0.7))
    
    # Create legend elements exactly as in the original
    legend_elements = []
    system_names = velocity_df['system_name'].unique()
    variant_names = ['1/2 Dilation Radius Variant', 'Reference', '"0" Dilation Radius Variant', 'Additional Point']
    
    for i, system in enumerate(system_names):
        for j, variant in enumerate(variant_names):
            label = f"{system.split('(')[0].strip()} {variant}"
            legend_elements.append(plt.Line2D([0], [0], marker=variant_markers[j], color=system_colors[i],
                               markersize=10, linestyle='None', label=label))
    
    plt.legend(handles=legend_elements, loc='best')
    
    # Use log scaling for better visualization
    plt.xscale('log')
    plt.yscale('log')
    plt.xlabel('Moment of Inertia (kg·m²)')
    plt.ylabel('Surface Velocity from 1N·m (m/s)')
    plt.title('Combined Surface Velocity vs Inertia for All Systems')
    plt.grid(True, which="both", ls="--")
    
    # Save the plot with the same name as the original
    filename = 'plots/combined_velocity.png'
    plt.savefig(filename)
    plt.close()
    
    print(f"Surface velocity plot saved as {filename}")
    return filename

def plot_combined_frequencies(rotational_df, harmonic_df):
    """
    Create combined plot of rotational and harmonic frequencies vs inertia
    exactly as in the original script
    
    Args:
        rotational_df: DataFrame containing rotational frequency data
        harmonic_df: DataFrame containing harmonic frequency data
    """
    plt.figure(figsize=(12, 8))
    
    # Create a mapping from system_name to a DataFrame with both frequency types
    system_names = rotational_df['system_name'].unique()
    
    # For each system, plot both frequencies
    for system_idx, system_name in enumerate(system_names):
        # Filter and sort data for this system type
        rot_sys_data = rotational_df[rotational_df['system_name'] == system_name].sort_values('moment_of_inertia')
        harm_sys_data = harmonic_df[harmonic_df['system_name'] == system_name].sort_values('moment_of_inertia')
        
        # Plot rotational frequencies with blue line
        plt.plot(
            rot_sys_data['moment_of_inertia'], 
            rot_sys_data['rotational_frequency'], 
            'o-',
            color='blue', 
            markersize=8, 
            markerfacecolor='black', 
            markeredgecolor='blue'
        )
        
        # Plot harmonic frequencies with red line
        plt.plot(
            harm_sys_data['moment_of_inertia'], 
            harm_sys_data['harmonic_frequency'], 
            'o-',
            color='red', 
            markersize=8, 
            markerfacecolor='black', 
            markeredgecolor='red'
        )
    
    # Add origin point with + marker
    plt.scatter([1.0], [1.0], color='black', marker='+', s=150)
    
    # Use log scaling for better visualization
    plt.xscale('log')
    plt.yscale('log')
    plt.xlabel('Moment of Inertia (kg·m²)')
    plt.ylabel('Frequency (Hz)')
    plt.title('Combined Rotational and Harmonic Frequencies vs Inertia')
    plt.grid(True, which="both", ls="--")
    
    # Add legend manually exactly like the original
    legend_elements = [
        plt.Line2D([0], [0], color='blue', linestyle='-', label='Rotational Frequency'),
        plt.Line2D([0], [0], color='red', linestyle='-', label='Harmonic Frequency'),
        plt.Line2D([0], [0], color='black', marker='+', linestyle='None', label='Origin (1e0, 1e0)')
    ]
    plt.legend(handles=legend_elements)
    
    # Tight layout as in the original
    plt.tight_layout()
    
    # Save with the same filename as the original
    filename = 'plots/combined_frequencies.png'
    plt.savefig(filename)
    plt.close()
    
    print(f"Combined frequencies plot saved as {filename}")
    return filename

def main():
    """Main function to read data and generate plots"""
    print("\n" + "="*80)
    print("INERTIA AND FREQUENCY RELATIONSHIP PLOTTER")
    print("="*80 + "\n")
    
    # Parse command line arguments
    velocity_file, rotational_file, harmonic_file = parse_arguments()
    
    # Read data from CSV files
    try:
        velocity_df = pd.read_csv(velocity_file)
        rotational_df = pd.read_csv(rotational_file)
        harmonic_df = pd.read_csv(harmonic_file)
        
        print(f"Successfully loaded data from CSV files:")
        print(f"- Velocity data: {velocity_file}")
        print(f"- Rotational frequency data: {rotational_file}")
        print(f"- Harmonic frequency data: {harmonic_file}")
        
    except Exception as e:
        print(f"Error loading data files: {e}")
        return
    
    # Create the plots - exactly matching the originals
    velocity_plot = plot_combined_velocity(velocity_df)
    frequency_plot = plot_combined_frequencies(rotational_df, harmonic_df)
    
    print(f"\nPlotting complete. Plots have been saved to the 'plots' directory.")
    print(f"- {velocity_plot}")
    print(f"- {frequency_plot}")

if __name__ == "__main__":
    main()