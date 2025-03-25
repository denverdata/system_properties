#!/usr/bin/env python
"""
Sphere Properties Calculator.

This script creates a UniformSphere object with specified mass and radius
and displays its physical properties.

Usage:
    python sphere_properties.py mass=1000 radius=10
    python sphere_properties.py mass=1000 radius=10 rotational_frequency=0.1

Note:
    - mass is in kilograms
    - radius is in meters
    - rotational_frequency is in hertz (optional)
    - omit rotational_frequency or set it to 0 for a non-rotating sphere
"""

import sys
import re
from uniform_sphere import UniformSphere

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
        print("Usage: python sphere_properties.py mass=1000 radius=10")
        print("Optional: rotational_frequency=<value>")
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
    
    # Create the sphere
    # Handle rotational_frequency specially - if it's 0 or not provided, set it to None
    rotational_freq = params.get('rotational_frequency')
    if rotational_freq == 0:
        rotational_freq = None

    sphere = UniformSphere(
        radius=params['radius'],
        mass=params['mass'],
        rotational_frequency=rotational_freq,
        name="Sphere from CLI parameters"
    )
    
    # Display properties
    print("\nSphere Properties:")
    print("-" * 40)
    sphere.print_properties()

if __name__ == "__main__":
    main()