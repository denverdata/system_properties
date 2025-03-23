"""
Main demonstration module for Newtonian physics system properties.

This module demonstrates the three system types with high precision inputs:
- Uniform Orbital System
- Uniform Sphere
- Uniform Disc

Each system is instantiated with parameters and displays its calculated properties.
"""

from decimal import Decimal, getcontext
from orbital_system import UniformOrbitalSystem
from uniform_sphere import UniformSphere
from uniform_disc import UniformDisc

def main():
    """Demonstrate all three physical system types with high precision inputs."""
    # Set high precision for calculations
    getcontext().prec = 50
    
    print("\n===== NEWTONIAN PHYSICS SYSTEM PROPERTIES DEMONSTRATION =====")
    
    # 1. ORBITAL SYSTEM
    print("\n1. ORBITAL SYSTEM EXAMPLE:")
    orbital = UniformOrbitalSystem(
        "5.9723700000000000000e24",    # m1 (kg)
        "7.3420000000000000000e22",    # m2 (kg)
        "6.3710000000000000000e6",     # r1 (m)
        "1.7370000000000000000e6",     # r2 (m)
        "3.8440000000000000000e8"      # r_o (m)
    )
    orbital.print_properties()
    
    # 2. UNIFORM SPHERE
    print("\n2. UNIFORM SPHERE EXAMPLE:")
    sphere = UniformSphere(
        "6.3710000000000000000e6",     # radius (m)
        "5.9723700000000000000e24",    # mass (kg)
        "1.1574074074074074074e-5"     # rotational frequency (Hz)
    )
    sphere.print_properties()
    
    # 3. UNIFORM DISC
    print("\n3. UNIFORM DISC EXAMPLE:")
    disc = UniformDisc(
        "3.0000000000000000000e3",      # radius (m)
        "5.0000000000000000000e2",      # thickness (m)
        "1.5000000000000000000e13",     # mass (kg)
        "2.0000000000000000000e-4"      # rotational frequency (Hz)
    )
    disc.print_properties()
    
    print("\n===== DEMONSTRATION COMPLETE =====")

if __name__ == "__main__":
    main()