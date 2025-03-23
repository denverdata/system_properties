"""
Test script to verify precision handling in physical system calculations.
"""

from decimal import Decimal, getcontext
from uniform_sphere import UniformSphere
import utils

def test_precision_handling():
    """Test how the system handles different precision inputs."""
    print("\n=== PRECISION HANDLING TEST ===")
    
    # High precision input (10 significant digits)
    print("\nTest with high precision input (10 significant digits):")
    high_precision = UniformSphere("6.3781366000e6", "5.9722e24")
    high_precision.print_properties()
    
    # Medium precision input (6 significant digits)
    print("\nTest with medium precision input (6 significant digits):")
    medium_precision = UniformSphere("6.37814e6", "5.9722e24")
    medium_precision.print_properties()
    
    # Low precision input (3 significant digits)
    print("\nTest with low precision input (3 significant digits):")
    low_precision = UniformSphere("6.38e6", "5.97e24")
    low_precision.print_properties()
    
    # Verify scientific notation formatting for different values
    print("\n=== SCIENTIFIC NOTATION FORMATTING TEST ===")
    test_values = [
        "0.0000123456789",
        "123456.789",
        "0.00000000456",
        "9876543210",
        "0.000000001"
    ]
    
    for value in test_values:
        decimal_value = Decimal(value)
        formatted = utils.format_scientific(decimal_value)
        print(f"Original: {value}, Formatted: {formatted}")

if __name__ == "__main__":
    test_precision_handling()