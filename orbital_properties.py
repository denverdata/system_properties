#!/usr/bin/env python
"""
Orbital System Properties Calculator.

This script creates a UniformOrbitalSystem object with specified masses, radii,
orbital radius, and optional rotational frequencies, then displays its physical properties.

Usage:
    python orbital_properties.py --mass1 1000 --mass2 100 --radius1 10 --radius2 5 --radius_o 100 [--rfreq1 0.1] [--rfreq2 0.2]

Note:
    - mass1, mass2 are masses in kilograms
    - radius1, radius2 are radii in meters
    - radius_o is orbital radius (distance between centers) in meters
    - rfreq1, rfreq2 are optional rotational frequencies of the bodies in hertz
"""

import sys
import argparse
from orbital_system import UniformOrbitalSystem

def main():
    """Main entry point for the script."""
    parser = argparse.ArgumentParser(description='Calculate and display properties of a uniform orbital system.')
    
    # Required parameters
    parser.add_argument('--mass1', type=float, required=True,
                        help='Mass of first body in kilograms')
    parser.add_argument('--mass2', type=float, required=True,
                        help='Mass of second body in kilograms')
    parser.add_argument('--radius1', type=float, required=True,
                        help='Radius of first body in meters')
    parser.add_argument('--radius2', type=float, required=True,
                        help='Radius of second body in meters')
    parser.add_argument('--radius_o', type=float, required=True,
                        help='Orbital radius (distance between centers) in meters')
    
    # Optional parameters
    parser.add_argument('--rfreq1', type=float, default=0.0,
                       help='Rotational frequency of first body in hertz (defaults to 0)')
    parser.add_argument('--rfreq2', type=float, default=0.0,
                       help='Rotational frequency of second body in hertz (defaults to 0)')
    
    args = parser.parse_args()
    
    # Create the orbital system
    orbital_system = UniformOrbitalSystem(
        m1=args.mass1,
        m2=args.mass2,
        r1=args.radius1,
        r2=args.radius2,
        r_o=args.radius_o,
        rfreq1=args.rfreq1,
        rfreq2=args.rfreq2,
        name="Orbital System from CLI parameters"
    )
    
    # Display properties
    print("\nOrbital System Properties:")
    print("-" * 40)
    orbital_system.print_properties()

if __name__ == "__main__":
    main()