"""
Demonstration of property getters and setters for each object type.

This script tests the getter and setter functionality for all object types,
showing how changing object properties triggers recalculation.
"""

from decimal import Decimal
from uniform_sphere import UniformSphere
from uniform_disc import UniformDisc
from orbital_system import UniformOrbitalSystem
import utils

def test_uniform_sphere():
    """Test getters and setters for UniformSphere class."""
    print("\n" + "="*50)
    print("TESTING UNIFORM SPHERE GETTERS AND SETTERS")
    print("="*50)

    # Create a uniform sphere instance
    sphere = UniformSphere(radius=6371000, mass=5.972e24, rotational_frequency=1.16e-5)
    
    # Print initial properties
    print("\nInitial properties:")
    sphere.print_properties()
    
    # Get values using getters
    print("\nGetting values using getters:")
    print(f"Radius: {utils.format_scientific(sphere.radius)} m")
    print(f"Mass: {utils.format_scientific(sphere.mass)} kg")
    print(f"Rotational frequency: {utils.format_scientific(sphere.rotational_frequency)} Hz")
    
    # Modify radius using setter and observe recalculation
    print("\nModifying radius (increasing by 10%):")
    new_radius = sphere.radius * Decimal('1.1')
    sphere.radius = new_radius
    
    print(f"New radius: {utils.format_scientific(sphere.radius)} m")
    print("\nRecalculated properties:")
    sphere.print_properties()
    
    # Modify mass using setter and observe recalculation
    print("\nModifying mass (increasing by 20%):")
    new_mass = sphere.mass * Decimal('1.2')
    sphere.mass = new_mass
    
    print(f"New mass: {utils.format_scientific(sphere.mass)} kg")
    print("\nRecalculated properties:")
    sphere.print_properties()
    
    # Modify rotational frequency using setter and observe recalculation
    print("\nModifying rotational frequency (doubling):")
    new_freq = sphere.rotational_frequency * Decimal('2')
    sphere.rotational_frequency = new_freq
    
    print(f"New rotational frequency: {utils.format_scientific(sphere.rotational_frequency)} Hz")
    print("\nRecalculated properties:")
    sphere.print_properties()

def test_uniform_disc():
    """Test getters and setters for UniformDisc class."""
    print("\n" + "="*50)
    print("TESTING UNIFORM DISC GETTERS AND SETTERS")
    print("="*50)
    
    # Create a uniform disc instance
    disc = UniformDisc(radius=6371000, thickness=100000, mass=5.972e24, rotational_frequency=1.16e-5)
    
    # Print initial properties
    print("\nInitial properties:")
    disc.print_properties()
    
    # Get values using getters
    print("\nGetting values using getters:")
    print(f"Radius: {utils.format_scientific(disc.radius)} m")
    print(f"Thickness: {utils.format_scientific(disc.thickness)} m")
    print(f"Mass: {utils.format_scientific(disc.mass)} kg")
    print(f"Rotational frequency: {utils.format_scientific(disc.rotational_frequency)} Hz")
    
    # Modify radius using setter and observe recalculation
    print("\nModifying radius (increasing by 10%):")
    new_radius = disc.radius * Decimal('1.1')
    disc.radius = new_radius
    
    print(f"New radius: {utils.format_scientific(disc.radius)} m")
    print("\nRecalculated properties:")
    disc.print_properties()
    
    # Modify thickness using setter and observe recalculation
    print("\nModifying thickness (doubling):")
    new_thickness = disc.thickness * Decimal('2')
    disc.thickness = new_thickness
    
    print(f"New thickness: {utils.format_scientific(disc.thickness)} m")
    print("\nRecalculated properties:")
    disc.print_properties()

def test_orbital_system():
    """Test getters and setters for UniformOrbitalSystem class."""
    print("\n" + "="*50)
    print("TESTING UNIFORM ORBITAL SYSTEM GETTERS AND SETTERS")
    print("="*50)
    
    # Create orbital system instance (Earth-Moon system)
    orbital = UniformOrbitalSystem(
        m1=5.972e24,  # Earth mass (kg)
        m2=7.348e22,  # Moon mass (kg)
        r1=6371000,   # Earth radius (m)
        r2=1737000,   # Moon radius (m)
        r_o=384400000 # Earth-Moon distance (m)
    )
    
    # Print initial properties
    print("\nInitial properties:")
    orbital.print_properties()
    
    # Get values using getters
    print("\nGetting values using getters:")
    print(f"Mass 1 (Earth): {utils.format_scientific(orbital.m1)} kg")
    print(f"Mass 2 (Moon): {utils.format_scientific(orbital.m2)} kg")
    print(f"Radius 1 (Earth): {utils.format_scientific(orbital.r1)} m")
    print(f"Radius 2 (Moon): {utils.format_scientific(orbital.r2)} m")
    print(f"Orbital radius: {utils.format_scientific(orbital.r_o)} m")
    
    # Modify orbital radius and observe recalculation
    print("\nModifying orbital radius (increasing by 10%):")
    new_orbital_radius = orbital.r_o * Decimal('1.1')
    orbital.r_o = new_orbital_radius
    
    print(f"New orbital radius: {utils.format_scientific(orbital.r_o)} m")
    print("\nRecalculated properties:")
    orbital.print_properties()
    
    # Modify mass of first body and observe recalculation
    print("\nModifying mass of first body (increasing by 20%):")
    new_m1 = orbital.m1 * Decimal('1.2')
    orbital.m1 = new_m1
    
    print(f"New mass 1: {utils.format_scientific(orbital.m1)} kg")
    print("\nRecalculated properties:")
    orbital.print_properties()

if __name__ == "__main__":
    print("Demonstrating property getters and setters for all object types.")
    test_uniform_sphere()
    test_uniform_disc()
    test_orbital_system()
    print("\nAll tests completed successfully!")