"""
System Objects Experiment Script

This script creates arrays of different physical system objects
for experimentation and property analysis.
"""

from orbital_system import UniformOrbitalSystem
from uniform_sphere import UniformSphere
from uniform_disc import UniformDisc
from decimal import Decimal
import constants


# Create 3 different orbital systems
orbital_systems = [
    # Earth-Moon system (approximate values)
    UniformOrbitalSystem(
        m1=10,  # Earth mass (kg)
        m2=1,  # Moon mass (kg)
        r1=1,   # Earth radius (m)
        r2=0.1,   # Moon radius (m)
        r_o=10,    # Average Earth-Moon distance (m)
        name="Earth-Moon System"
    ),
    
    # Sun-Earth system (approximate values)
    UniformOrbitalSystem(
        m1=1.99e30,  # Sun mass (kg)
        m2=5.97e24,  # Earth mass (kg)
        r1=6.96e8,   # Sun radius (m)
        r2=6.37e6,   # Earth radius (m)
        r_o=1.50e11,   # Average Sun-Earth distance (m)
        name="Sun-Earth System"
    ),
    
    # Binary star system (hypothetical)
    UniformOrbitalSystem(
        m1=2.0e30,   # Star 1 mass (kg)
        m2=1.5e30,   # Star 2 mass (kg)
        r1=7.0e8,    # Star 1 radius (m)
        r2=6.0e8,    # Star 2 radius (m)
        r_o=5.0e10,    # Orbital separation (m)
        name="Binary Star System"
    )
]

# Create 3 different spheres
spheres = [
    # Earth-like planet
    UniformSphere(
        radius=6.37e6,     # Earth radius (m)
        mass=5.97e24,      # Earth mass (kg)
        rotational_frequency=1.16e-5,  # ~1 rotation per day (Hz)
        name="Earth-like Planet"
    ),
    
    # Neutron star (compact object)
    UniformSphere(
        radius=1.0e4,      # 10 km radius (m)
        mass=2.0e30,       # ~Solar mass (kg)
        rotational_frequency=100.0,  # Fast rotation (Hz)
        name="Neutron Star"
    ),
    
    # Asteroid (no rotation)
    UniformSphere(
        radius=5.0e3,      # 5 km radius (m)
        mass=7.0e13,       # (kg)
        rotational_frequency=None,  # No rotation
        name="Asteroid"
    ),

    #simple classic example
    UniformSphere(
        radius=1,
        mass=1,
        rotational_frequency=1,  # 1 (Hz)
        name="Simple Classic Sphere"
    ),

    #isometrically scaled classic example
    UniformSphere(
        radius=1,
        mass=1,
        rotational_frequency=1,  # 1 (Hz)
        name="Isometrically Scaled Sphere"
    ),

    #homothetically scaled classic example
    UniformSphere(
        radius=1,
        mass=1,
        rotational_frequency=1,  # 1 (Hz)
        name="Homothetically Scaled Sphere"
    ),
]

# Create 3 different discs
discs = [
    # Rapidly rotating accretion disc
    UniformDisc(
        radius=1.0e8,       # 100,000 km radius (m)
        thickness=1.0e6,     # 1,000 km thickness (m)
        mass=1.0e26,         # (kg)
        rotational_frequency=0.001,  # (Hz)
        name="Accretion Disc"
    ),
    
    # Galaxy-like disc (very thin)
    UniformDisc(
        radius=5.0e20,       # ~50,000 light years (m)
        thickness=1.0e18,     # ~100 light years (m)
        mass=1.0e41,         # ~Milky Way mass (kg)
        rotational_frequency=1.0e-15,  # Very slow rotation (Hz)
        name="Galaxy-like Disc"
    ),
    
    # Protoplanetary disc (no rotation specified)
    UniformDisc(
        radius=1.0e13,       # ~100 AU (m)
        thickness=1.0e11,     # (m)
        mass=2.0e30,         # ~Solar mass (kg)
        rotational_frequency=None,  # No rotation specified
        name="Protoplanetary Disc"
    ),

    # Classic disc
    UniformDisc(
        radius=2,               #m
        thickness=1,            # (m)
        mass=10,                #kg
        rotational_frequency=1,  # 1 hz
        name="Classic Disc"
    ),

    # isometric Classic disc
    UniformDisc(
        radius=4,               #m
        thickness=2,            # (m)
        mass=80,                #kg
        rotational_frequency=1,  # 1 hz
        name="Isometric Classic Disc"
    ),

    # homothetic classic disc
    UniformDisc(
        radius=1,               #m
        thickness=0.5,          # (m)
        mass=10,                #kg
        rotational_frequency=1,  # 1 hz
        name="Homothetic Classic Disc"
    )
]

def main():
    print("Starting system objects experiment...")
    
    # Orbital systems
    for i, system in enumerate(orbital_systems):
        print(f"\nOrbital System #{i+1}")
        print("=" * 40)
        system.print_properties()
        print("=" * 40)
        
    # Uniform spheres
    for i, sphere in enumerate(spheres):
        print(f"\nSphere #{i+1}")
        print("=" * 40)
        sphere.print_properties()
        print("=" * 40)
        
    # Uniform discs
    for i, disc in enumerate(discs):
        print(f"\nDisc #{i+1}")
        print("=" * 40)
        disc.print_properties()
        print("=" * 40)
    
    # === EXPERIMENTS YOU CAN TRY ===
    # 1. Modify object properties and observe changes:
    #    orbital_systems[0].m1 = 6.0e24
    #    spheres[1].rotational_frequency = 200.0
    #    discs[0].thickness = 2.0e6
    #    print("Updated Orbital System:")
    #    orbital_systems[0].print_properties()
    #
    # 2. Access all calculated properties:
    #    props = orbital_systems[0].get_properties()
    #    for key, value in props.items():
    #        print(f'{key}: {value}')
    #
    # 3. Print detailed formatted properties:
    #    orbital_systems[0].print_properties()
    #    spheres[1].print_properties()
    #    discs[2].print_properties()
    #
    # 4. Create new objects with custom parameters:
    #    new_sphere = UniformSphere(radius=1.0e5, mass=1.0e20, rotational_frequency=0.1)
    #    new_sphere.print_properties()
    #
    # 5. Generate a data series with varying parameters:
    #    # Configure a single parameter variation
    #    spheres[0].configure_dataset('radius', 6.0e6, 7.0e6, ['surface_gravity', 'escape_velocity'])
    #    data = spheres[0].generate_series(10)  # Generate 10 data points
    #    for point in data[:3]:  # Print first 3 points
    #        print(point)
    #
    #    # Export to CSV
    #    # spheres[0].to_csv('sphere_radius_variation.csv')

if __name__ == "__main__":
    main()