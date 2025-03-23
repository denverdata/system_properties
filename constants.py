"""
Physical constants module for high-precision calculations.

This module provides physical constants with maximum reasonable precision
for use in Newtonian physics calculations.
"""

from decimal import Decimal, getcontext

# Set global precision for Decimal operations
# This can be adjusted based on project needs
getcontext().prec = 50

# Gravitational constant (G) in m^3 kg^-1 s^-2
G = Decimal('6.67430e-11')

# Pi with high precision
PI = Decimal('3.1415926535897932384626433832795028841971693993751058209749445923')

# Speed of light in vacuum (c) in m/s
SPEED_OF_LIGHT = Decimal('2.99792458e8')

# Other constants can be added as needed