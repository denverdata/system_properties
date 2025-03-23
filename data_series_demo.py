"""
Demonstration of data series generation and CSV export functionality.

This script demonstrates how to use the new data series generation
and CSV export features with all three physical system types.
"""

from orbital_system import UniformOrbitalSystem
from uniform_sphere import UniformSphere
from uniform_disc import UniformDisc
import os

def demo_single_parameter_variation():
    """Demonstrate single parameter variation with UniformSphere."""
    print("\n===== SINGLE PARAMETER VARIATION DEMO =====")
    
    # Initialize a sphere with Earth-like properties
    print("\nInitializing Earth-like sphere...")
    sphere = UniformSphere(
        radius="6.37e6",     # Earth radius (m)
        mass="5.97e24",      # Earth mass (kg)
        rotational_frequency="1.16e-5"  # Earth rotation (Hz)
    )
    
    # Show initial properties
    sphere.print_properties()
    
    # Configure dataset to vary radius from 0.8 to 1.2 Earth radii
    print("\nConfiguring dataset to vary radius from 5.0e6 to 8.0e6 meters...")
    sphere.configure_dataset(
        param_name="radius",
        start_value="5.0e6",
        end_value="8.0e6",
        other_props=["volume", "surface_gravity", "escape_velocity"]
    )
    
    # Generate data series with 5 intervals (6 data points)
    print("\nGenerating data series with 5 intervals...")
    data = sphere.generate_series(intervals=5)
    
    # Display first few data points
    print("\nFirst 3 data points:")
    for i, point in enumerate(data[:3]):
        print(f"\nPoint {i+1}:")
        for key, value in point.items():
            print(f"  {key}: {value}")
    
    # Export to CSV
    csv_file = "sphere_radius_variation.csv"
    print(f"\nExporting data to {csv_file}...")
    sphere.to_csv(csv_file)
    
    print(f"Data successfully exported to {csv_file}")
    print(f"Generated {len(data)} data points")


def demo_dual_parameter_variation():
    """Demonstrate dual parameter variation with UniformOrbitalSystem."""
    print("\n===== DUAL PARAMETER VARIATION DEMO =====")
    
    # Initialize Earth-Moon system
    print("\nInitializing Earth-Moon system...")
    orbital = UniformOrbitalSystem(
        m1="5.97e24",    # Earth mass (kg)
        m2="7.34e22",    # Moon mass (kg)
        r1="6.37e6",     # Earth radius (m)
        r2="1.74e6",     # Moon radius (m)
        r_o="3.84e8"     # Earth-Moon distance (m)
    )
    
    # Show initial properties
    orbital.print_properties()
    
    # Configure dual dataset - varying Earth mass and orbital distance
    print("\nConfiguring dual dataset to vary Earth mass and orbital distance...")
    orbital.configure_dual_dataset(
        param1="m1", start1="5.0e24", end1="7.0e24",
        param2="r_o", start2="3.0e8", end2="4.5e8",
        other_props=["orbital_period", "total_energy", "barycenter_distance"]
    )
    
    # Generate data series with 4x4 grid (25 points)
    print("\nGenerating data series with 4x4 grid...")
    data = orbital.generate_series_3d(intervals_x=4, intervals_y=4)
    
    # Display summary
    print(f"\nGenerated {len(data)} data points")
    
    # Export to CSV
    csv_file = "orbital_parameter_study.csv"
    print(f"\nExporting data to {csv_file}...")
    orbital.to_csv(csv_file)
    
    print(f"Data successfully exported to {csv_file}")


def demo_disc_parameter_variation():
    """Demonstrate parameter variation with UniformDisc."""
    print("\n===== DISC PARAMETER VARIATION DEMO =====")
    
    # Initialize a disc system
    print("\nInitializing disc system...")
    disc = UniformDisc(
        radius="3.0e3",      # radius (m)
        thickness="5.0e2",    # thickness (m)
        mass="1.5e13",       # mass (kg)
        rotational_frequency="2.0e-4"  # rotation (Hz)
    )
    
    # Show initial properties
    disc.print_properties()
    
    # Configure dataset to vary rotational frequency
    print("\nConfiguring dataset to vary rotational frequency...")
    disc.configure_dataset(
        param_name="rotational_frequency",
        start_value="1.0e-4",
        end_value="3.0e-4",
        other_props=["angular_velocity", "rotational_kinetic_energy", 
                     "angular_momentum", "equatorial_tangential_velocity"]
    )
    
    # Generate data series with 10 intervals
    print("\nGenerating data series with 10 intervals...")
    data = disc.generate_series(intervals=10)
    
    # Export to CSV
    csv_file = "disc_rotation_study.csv"
    print(f"\nExporting data to {csv_file}...")
    disc.to_csv(csv_file)
    
    print(f"Data successfully exported to {csv_file}")
    print(f"Generated {len(data)} data points")


def main():
    """Run all demonstration functions."""
    print("\n===== DATA SERIES GENERATION AND CSV EXPORT DEMO =====")
    
    # Demonstrate single parameter variation
    demo_single_parameter_variation()
    
    # Demonstrate dual parameter variation
    demo_dual_parameter_variation()
    
    # Demonstrate disc parameter variation
    demo_disc_parameter_variation()
    
    # List generated CSV files
    print("\n===== GENERATED CSV FILES =====")
    csv_files = [f for f in os.listdir('.') if f.endswith('.csv')]
    for file in csv_files:
        print(f"- {file}")


if __name__ == "__main__":
    main()