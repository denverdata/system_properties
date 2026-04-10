"""Run requested uniform sphere cases."""

from decimal import Decimal, getcontext
from uniform_sphere import UniformSphere
import constants

getcontext().prec = 50

# Case 7 radius = Schwarzschild radius for M = 1.9885e30
M_case7 = Decimal('1.9885e30')
rs_case7 = Decimal('2') * constants.G * M_case7 / (constants.SPEED_OF_LIGHT ** 2)

cases = [
    (1,  '1',         '1'),
    (2,  '2',         '8'),
    (3,  '1e7',       '1e30'),
    (4,  '1.98031e-7','1e20'),
    (5,  '6.9570e8',  '1.9885e30'),
    (6,  '2955',      '1.9885e30'),
    (7,  rs_case7,    M_case7),
    (8,  '1e8',       '1e30'),
    (9,  '1e8',       '1e24'),
    (10, '1e7',       '1e27'),
]

for num, radius, mass in cases:
    print(f"\n===== CASE {num} =====")
    s = UniformSphere(radius, mass, name=f"Case {num}")
    s.print_properties()
