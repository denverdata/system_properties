"""Run additional uniform sphere cases independently."""

from decimal import getcontext
from uniform_sphere import UniformSphere

getcontext().prec = 50

cases = [
    (1, '1e5', '1e30'),
    (2, '1e8', '1e24'),
]

for num, radius, mass in cases:
    print(f"\n===== CASE {num} =====")
    s = UniformSphere(radius, mass, name=f"Case {num}")
    s.print_properties()
