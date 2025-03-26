#!/usr/bin/env python
"""
Disc Properties Calculator.

This script creates a UniformDisc object with specified mass, radius, and thickness
and displays its physical properties.

Usage:
    python disc_properties.py --mass 1000 --radius 10 --thick 2
    python disc_properties.py --mass 1000 --radius 10 --thick 2 --freq 0.1

Note:
    - mass is in kilograms
    - radius is in meters
    - thick is in meters
    - freq is in hertz (optional)
    - omit freq or set it to 0 for a non-rotating disc
"""

import sys
import argparse
from uniform_disc import UniformDisc

def main():
    """Main entry point for the script."""
    parser = argparse.ArgumentParser(description='Calculate and display physical properties of a uniform disc.')
    
    # Required parameters
    parser.add_argument('--mass', type=float, required=True,
                        help='Mass of the disc in kilograms')
    parser.add_argument('--radius', type=float, required=True,
                        help='Radius of the disc in meters')
    parser.add_argument('--thick', type=float, required=True,
                        help='Thickness of the disc in meters')
    
    # Optional parameter
    parser.add_argument('--freq', type=float, default=0.0,
                        help='Rotational frequency in hertz (defaults to 0)')
    
    args = parser.parse_args()
    
    # Handle initial rotational frequency - if it's 0, set it to None
    rotational_freq = args.freq
    if rotational_freq == 0:
        rotational_freq = None

    # Create the disc
    disc = UniformDisc(
        radius=args.radius,
        thickness=args.thick,
        mass=args.mass,
        rfreq=rotational_freq,
        name="Disc from CLI parameters"
    )
    
    # Display properties
    print("\nDisc Properties:")
    print("-" * 40)
    disc.print_properties()

if __name__ == "__main__":
    main()