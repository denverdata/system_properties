#!/usr/bin/env python
"""
Disc Properties Calculator.

This script creates a UniformDisc object with specified mass, radius, and thick
and displays its physical properties.

Usage:
    python disc_properties.py mass=1000 radius=10 thick=2
    python disc_properties.py mass=1000 radius=10 thick=2 freq=0.1

Note:
    - mass is in kilograms
    - radius is in meters
    - thick is in meters
    - freq is in hertz (optional)
    - omit freq or set it to 0 for a non-rotating disc
"""

import sys
import re
from uniform_disc import UniformDisc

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
        print("Usage: python disc_properties.py mass=1000 radius=10 thick=2")
        print("Optional initial frequency: freq=<value>")
        sys.exit(1)
    
    # Parse the arguments
    params = parse_arguments(args)
    
    # Check required parameters
    if 'mass' not in params:
        print("Error: 'mass' parameter is required (in kg)")
        sys.exit(1)
    
    if 'radius' not in params:
        print("Error: 'radius' parameter is required (in meters)")
        sys.exit(1)
        
    if 'thick' not in params:
        print("Error: 'thick' parameter is required (in meters)")
        sys.exit(1)
    
    # Create the disc
    # Handle initial rotational frequency - if it's 0 or not provided, set it to None
    rotational_freq = params.get('freq')
    if rotational_freq == 0:
        rotational_freq = None

    disc = UniformDisc(
        radius=params['radius'],
        thickness=params['thick'],
        mass=params['mass'],
        rfreq=rotational_freq,
        name="Disc from CLI parameters"
    )
    
    # Display properties
    print("\nDisc Properties:")
    print("-" * 40)
    disc.print_properties()

if __name__ == "__main__":
    main()