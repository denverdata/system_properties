#!/usr/bin/env python3
"""
Test script to demonstrate custom user input functionality.
"""

from decimal import Decimal, getcontext
from orbital_system import UniformOrbitalSystem
from uniform_sphere import UniformSphere
from uniform_disc import UniformDisc

def get_user_input():
    """Simulate getting user input for different system types."""
    print("\n=== CUSTOM INPUT TEST ===")
    
    # Test 1: Custom orbital system
    print("\n--- Custom Orbital System ---")
    print("Example: Jupiter and Saturn in a hypothetical binary system")
    
    m1 = "1.8982e27"  # Jupiter mass (kg)
    m2 = "5.6834e26"  # Saturn mass (kg)
    r1 = "6.9911e7"   # Jupiter radius (m)
    r2 = "5.8232e7"   # Saturn radius (m)
    r_o = "7.0e11"    # Hypothetical orbital distance (m)
    
    print(f"Mass 1 (Jupiter): {m1} kg")
    print(f"Mass 2 (Saturn): {m2} kg")
    print(f"Radius 1 (Jupiter): {r1} m")
    print(f"Radius 2 (Saturn): {r2} m")
    print(f"Orbital Distance: {r_o} m")
    
    orbital_system = UniformOrbitalSystem(m1, m2, r1, r2, r_o)
    orbital_system.print_properties()
    
    # Test 2: Custom uniform sphere
    print("\n--- Custom Uniform Sphere ---")
    print("Example: A hypothetical exoplanet")
    
    radius = "9.5e6"      # 9500 km radius
    mass = "8.25e24"      # Mass
    rotation = "1.2e-5"   # Rotation frequency
    
    print(f"Radius: {radius} m")
    print(f"Mass: {mass} kg")
    print(f"Rotation Frequency: {rotation} Hz")
    
    sphere = UniformSphere(radius, mass, rotation)
    sphere.print_properties()
    
    # Test 3: Custom uniform disc
    print("\n--- Custom Uniform Disc ---")
    print("Example: A hypothetical accretion disc")
    
    disc_radius = "2.5e10"    # 25 million km radius
    disc_thickness = "5.0e8"  # 500,000 km thickness
    disc_mass = "3.2e28"      # Mass
    disc_rotation = "5.0e-8"  # Rotation frequency
    
    print(f"Radius: {disc_radius} m")
    print(f"Thickness: {disc_thickness} m")
    print(f"Mass: {disc_mass} kg")
    print(f"Rotation Frequency: {disc_rotation} Hz")
    
    disc = UniformDisc(disc_radius, disc_thickness, disc_mass, disc_rotation)
    disc.print_properties()

if __name__ == "__main__":
    # Set high precision for calculations
    getcontext().prec = 15
    get_user_input()