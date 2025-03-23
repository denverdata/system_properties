"""
Simple demonstration of all three physical system types.
"""

from orbital_system import UniformOrbitalSystem
from uniform_sphere import UniformSphere
from uniform_disc import UniformDisc

def main():
    """Demonstrate all three system types with a simple example of each."""
    print("\n===== SIMPLE DEMONSTRATION OF ALL THREE SYSTEMS =====")
    
    # 1. ORBITAL SYSTEM
    print("\n1. ORBITAL SYSTEM EXAMPLE:")
    orbital = UniformOrbitalSystem(
        "5.97e24",    # m1 (kg)
        "7.34e22",    # m2 (kg)
        "6.37e6",     # r1 (m)
        "1.74e6",     # r2 (m)
        "3.84e8"      # r_o (m)
    )
    orbital.print_properties()
    
    # 2. UNIFORM SPHERE
    print("\n2. UNIFORM SPHERE EXAMPLE:")
    sphere = UniformSphere(
        "6.37e6",     # radius (m)
        "5.97e24",    # mass (kg)
        "1.16e-5"     # rotational frequency (Hz)
    )
    sphere.print_properties()
    
    # 3. UNIFORM DISC
    print("\n3. UNIFORM DISC EXAMPLE:")
    disc = UniformDisc(
        "3.0e3",      # radius (m)
        "5.0e2",      # thickness (m)
        "1.5e13",     # mass (kg)
        "2.0e-4"      # rotational frequency (Hz)
    )
    disc.print_properties()

if __name__ == "__main__":
    main()