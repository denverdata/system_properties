#!/usr/bin/env python
"""
Sphere Properties Calculator.

This script creates a UniformSphere object with specified mass and radius
and displays its physical properties.

Usage:
    python sphere_properties.py --mass 1000 --radius 10
    python sphere_properties.py --mass 1000 --radius 10 --freq 0.1

Note:
    - mass is in kilograms
    - radius is in meters
    - freq is in hertz (optional)
    - omit freq or set it to 0 for a non-rotating sphere
"""

import sys
import argparse
from uniform_sphere import UniformSphere

def main():
    """Main entry point for the script."""
    parser = argparse.ArgumentParser(description='Calculate and display physical properties of a uniform sphere.')
    
    # Required parameters
    parser.add_argument('--mass', type=float, required=True, help='Mass of the sphere in kilograms')
    parser.add_argument('--radius', type=float, required=True, help='Radius of the sphere in meters')
    
    # Optional parameter
    parser.add_argument('--freq', type=float, default=0.0, help='Rotational frequency in hertz (defaults to 0)')
    
    args = parser.parse_args()
    
    # Handle initial rotational frequency - if it's 0, set it to None
    rotational_freq = args.freq
    if rotational_freq == 0:
        rotational_freq = None

    # Create the sphere
    sphere = UniformSphere(
        radius=args.radius,
        mass=args.mass,
        rotational_frequency=rotational_freq,
        name="Sphere from CLI parameters"
    )
    
    # Display properties
    print("\nSphere Properties:")
    print("-" * 40)
    sphere.print_properties()

if __name__ == "__main__":
    main()