"""
Demonstration script showing all three physical system types.

This script provides a clear demonstration of creating and using
all three system types: UniformOrbitalSystem, UniformSphere, and UniformDisc.
"""

from decimal import Decimal, getcontext
from orbital_system import UniformOrbitalSystem
from uniform_sphere import UniformSphere
from uniform_disc import UniformDisc

# Set high precision for calculations
getcontext().prec = 50

def main():
    """Demonstrate all three system types."""
    print("\n===== PHYSICAL SYSTEMS DEMONSTRATION =====")
    
    # ===== ORBITAL SYSTEM DEMONSTRATION =====
    print("\n\n===== 1. UNIFORM ORBITAL SYSTEM =====")
    print("Example: Earth-Moon system")
    
    # Create the orbital system with high-precision values
    earth_mass = "5.9723700000000000000e24"  # kg
    moon_mass = "7.3420000000000000000e22"   # kg
    earth_radius = "6.3710000000000000000e6"  # m
    moon_radius = "1.7370000000000000000e6"   # m
    orbital_distance = "3.8440000000000000000e8"  # m
    
    print(f"Parameters:")
    print(f"  m1 (Earth mass): {earth_mass} kg")
    print(f"  m2 (Moon mass): {moon_mass} kg")
    print(f"  r1 (Earth radius): {earth_radius} m")
    print(f"  r2 (Moon radius): {moon_radius} m")
    print(f"  r_o (Orbital distance): {orbital_distance} m")
    
    # Instantiate the orbital system
    print("\nInstantiating orbital system...")
    earth_moon = UniformOrbitalSystem(earth_mass, moon_mass, earth_radius, moon_radius, orbital_distance)
    
    # Display properties
    print("\nOrbital system properties:")
    earth_moon.print_properties()
    
    # ===== UNIFORM SPHERE DEMONSTRATION =====
    print("\n\n===== 2. UNIFORM SPHERE =====")
    print("Example: Earth (with rotation)")
    
    # Create the sphere with high-precision values
    earth_radius = "6.3710000000000000000e6"    # m
    earth_mass = "5.9723700000000000000e24"   # kg
    earth_rotation = "1.1574074074074074074e-5"  # Hz (exactly 1 rotation per day)
    
    print(f"Parameters:")
    print(f"  Radius: {earth_radius} m")
    print(f"  Mass: {earth_mass} kg")
    print(f"  Rotational frequency: {earth_rotation} Hz")
    
    # Instantiate the sphere
    print("\nInstantiating uniform sphere...")
    earth = UniformSphere(earth_radius, earth_mass, earth_rotation)
    
    # Display properties
    print("\nUniform sphere properties:")
    earth.print_properties()
    
    # Non-rotating example
    print("\nExample: Asteroid (non-rotating)")
    asteroid_radius = "5.0000000000000000000e3"  # 5 km
    asteroid_mass = "7.5000000000000000000e12"   # 7.5e12 kg
    
    print(f"Parameters:")
    print(f"  Radius: {asteroid_radius} m")
    print(f"  Mass: {asteroid_mass} kg")
    print(f"  Rotational frequency: None")
    
    # Instantiate the non-rotating sphere
    print("\nInstantiating non-rotating uniform sphere...")
    asteroid = UniformSphere(asteroid_radius, asteroid_mass)
    
    # Display properties
    print("\nNon-rotating uniform sphere properties:")
    asteroid.print_properties()
    
    # ===== UNIFORM DISC DEMONSTRATION =====
    print("\n\n===== 3. UNIFORM DISC =====")
    print("Example: Accretion disc")
    
    # Create the disc with high-precision values
    disc_radius = "3.0000000000000000000e3"     # 3 km
    disc_thickness = "5.0000000000000000000e2"  # 500 m
    disc_mass = "1.5000000000000000000e13"      # 1.5e13 kg
    disc_rotation = "2.0000000000000000000e-4"  # 0.0002 Hz
    
    print(f"Parameters:")
    print(f"  Radius: {disc_radius} m")
    print(f"  Thickness: {disc_thickness} m")
    print(f"  Mass: {disc_mass} kg")
    print(f"  Rotational frequency: {disc_rotation} Hz")
    
    # Instantiate the disc
    print("\nInstantiating uniform disc...")
    disc = UniformDisc(disc_radius, disc_thickness, disc_mass, disc_rotation)
    
    # Display properties
    print("\nUniform disc properties:")
    disc.print_properties()
    
    print("\n===== DEMONSTRATION COMPLETE =====")

if __name__ == "__main__":
    main()