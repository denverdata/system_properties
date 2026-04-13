"""Run uniform sphere property sheets for all systems in pair input files."""

import csv
from decimal import Decimal, getcontext
from uniform_sphere import UniformSphere
from compare_pairs import resolve_radius_token

getcontext().prec = 50

INPUT_FILES = ['pair_inputs_cases.csv', 'pair_inputs_standard.csv']

systems = []
seen = set()

for csvfile in INPUT_FILES:
    with open(csvfile, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            pid = row['pair_id']
            ra = resolve_radius_token(row['sys_a_radius'], row['sys_a_mass'], row['sys_b_mass'])
            rb = resolve_radius_token(row['sys_b_radius'], row['sys_a_mass'], row['sys_b_mass'])
            ma = row['sys_a_mass']
            mb = row['sys_b_mass']

            for label, r, m in [(f'{pid} sys_a', ra, ma), (f'{pid} sys_b', rb, mb)]:
                key = (str(r), str(m))
                if key not in seen:
                    seen.add(key)
                    systems.append((label, r, m))

for label, r, m in systems:
    print(f"\n===== {label} =====")
    s = UniformSphere(r, m, name=label)
    s.print_properties()
