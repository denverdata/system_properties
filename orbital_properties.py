#!/usr/bin/env python
"""
Orbital System Properties Calculator.

This script creates a UniformOrbitalSystem object with specified masses, radii,
and orbital radius, then displays its physical properties.

Usage:
    python orbital_properties.py mass1=1000 mass2=100 radius1=10 radius2=5 radius_o=100

Note:
    - mass1, mass2 are masses in kilograms
    - radius1, radius2 are radii in meters
    - radius_o is orbital radius (distance between centers) in meters
"""

import sys
import re
from orbital_system import UniformOrbitalSystem

def parse_arguments(args):
    """
    Parse command line arguments in the format param=value.
    
    Args:
        args: Command line arguments
        
    Returns:
        dict: Dictionary of parameter names and values
    """
    params = {}
    
    for arg in args:
        # Match param=value format
        match = re.match(r'(\w+)=([\d\.]+)', arg)
        if match:
            param_name, param_value = match.groups()
            params[param_name] = float(param_value)
        else:
            print(f"Warning: Ignoring malformed argument '{arg}'. Use format 'param=value'.")
    
    return params

def main():
    """Main entry point for the script."""
    # Skip the script name in sys.argv[0]
    args = sys.argv[1:]
    
    if not args:
        print("Usage: python orbital_properties.py mass1=1000 mass2=100 radius1=10 radius2=5 radius_o=100")
        sys.exit(1)
    
    # Parse the arguments
    params = parse_arguments(args)
    
    # Check required parameters
    if 'mass1' not in params:
        print("Error: 'mass1' parameter is required (mass of first body in kg)")
        sys.exit(1)
    
    if 'mass2' not in params:
        print("Error: 'mass2' parameter is required (mass of second body in kg)")
        sys.exit(1)
        
    if 'radius1' not in params:
        print("Error: 'radius1' parameter is required (radius of first body in meters)")
        sys.exit(1)
        
    if 'radius2' not in params:
        print("Error: 'radius2' parameter is required (radius of second body in meters)")
        sys.exit(1)
        
    if 'radius_o' not in params:
        print("Error: 'radius_o' parameter is required (orbital radius in meters)")
        sys.exit(1)
    
    # Create the orbital system
    orbital_system = UniformOrbitalSystem(
        m1=params['mass1'],
        m2=params['mass2'],
        r1=params['radius1'],
        r2=params['radius2'],
        r_o=params['radius_o'],
        name="Orbital System from CLI parameters"
    )
    
    # Display properties
    print("\nOrbital System Properties:")
    print("-" * 40)
    orbital_system.print_properties()

if __name__ == "__main__":
    main()