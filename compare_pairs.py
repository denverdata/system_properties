"""
Compare pairs of uniform spheres.

Reads pairs from pair_inputs.csv. For each pair, instantiates two
UniformSphere objects in the order they appear in the CSV (system 1 =
sys_a, system 2 = sys_b), retrieves values from the spheres, computes a
row of comparison values, and writes the result as a markdown table to
pair_comparisons.md (and prints it to stdout).

All ratios are oriented system_1 / system_2, in that order, throughout.
"""

import csv
import sys
from decimal import Decimal, getcontext
import constants
from uniform_sphere import UniformSphere

getcontext().prec = 50


def resolve_radius_token(value, sys_a_mass, sys_b_mass):
    """Substitute [r_1_s] or [r_2_s] tokens with the corresponding Schwarzschild
    radius computed at full Decimal precision from the referenced mass.

    [r_1_s] -> 2 * G * sys_a_mass / c²
    [r_2_s] -> 2 * G * sys_b_mass / c²

    Any other value is passed through unchanged.
    """
    stripped = value.strip() if isinstance(value, str) else value
    if stripped == '[r_1_s]':
        m = Decimal(sys_a_mass)
        return Decimal('2') * constants.G * m / (constants.SPEED_OF_LIGHT ** 2)
    if stripped == '[r_2_s]':
        m = Decimal(sys_b_mass)
        return Decimal('2') * constants.G * m / (constants.SPEED_OF_LIGHT ** 2)
    return value

DEFAULT_INPUT_FILE = 'pair_inputs.csv'
OUTPUT_FILE = 'pair_comparisons.md'

DEGERLIA_CONSTANT = Decimal('6.73295e26')


def format_full(value):
    """Format value to 6 significant figures in scientific E notation."""
    return f"{float(Decimal(value)):.5E}"


def format_td_ratio(value):
    """Format gravitational time-dilation ratio.

    Keeps the leading run of 9s plus 5 more significant digits.
    If there are no leading 9s, falls back to full precision.
    """
    val = Decimal(value)
    s = f"{val:.50E}"
    mantissa_str, _ = s.split('E')
    digits_only = mantissa_str.lstrip('-+').replace('.', '')
    nines_count = 0
    for c in digits_only:
        if c == '9':
            nines_count += 1
        else:
            break
    if nines_count == 0:
        return format_full(val)
    sig_figs = min(nines_count + 5, 50)
    return f"{val:.{sig_figs - 1}E}"


def safe(fn, fmt=None):
    """Run fn() and format result, returning '---' on any failure."""
    if fmt is None:
        fmt = format_full
    try:
        return fmt(fn())
    except Exception:
        return '---'


def compute_row(sys_a_radius, sys_a_mass, sys_b_radius, sys_b_mass):
    """Build the dict of column values for one pair.

    System 1 = sys_a, System 2 = sys_b. All ratios oriented 1/2.
    """
    try:
        s1 = UniformSphere(sys_a_radius, sys_a_mass)
        s2 = UniformSphere(sys_b_radius, sys_b_mass)
    except Exception:
        return {key: '---' for key in ROW_KEYS}

    I1 = s1._properties['moment_of_inertia']
    I2 = s2._properties['moment_of_inertia']
    rs1 = s1._properties['schwarzschild_radius']
    rs2 = s2._properties['schwarzschild_radius']
    gtd1 = s1._properties['gravitational_time_dilation']
    gtd2 = s2._properties['gravitational_time_dilation']

    m1 = s1.mass
    r1 = s1.radius
    m2 = s2.mass
    r2 = s2.radius

    return {
        'm_1 (kg)': safe(lambda: m1),
        'r_1 (m)': safe(lambda: r1),
        'I_1 (kg·m²)': safe(lambda: I1),
        'D_1 (kg/m)': safe(lambda: m1 / r1),
        'D_1_norm': safe(lambda: (m1 / r1) / DEGERLIA_CONSTANT),
        'r_s_1 (m)': safe(lambda: rs1),
        'gtd_1': safe(lambda: gtd1, fmt=format_td_ratio),
        'm_2 (kg)': safe(lambda: m2),
        'r_2 (m)': safe(lambda: r2),
        'I_2 (kg·m²)': safe(lambda: I2),
        'D_2 (kg/m)': safe(lambda: m2 / r2),
        'D_2_norm': safe(lambda: (m2 / r2) / DEGERLIA_CONSTANT),
        'r_s_2 (m)': safe(lambda: rs2),
        'gtd_2': safe(lambda: gtd2, fmt=format_td_ratio),
        'I_1/I_2': safe(lambda: I1 / I2),
        '(I_1/I_2)^(1/5)': safe(lambda: (I1 / I2) ** (Decimal('1') / Decimal('5'))),
        'D_2/D_1': safe(lambda: (m2 * r1) / (m1 * r2)),
        'gtd_1/gtd_2': safe(lambda: gtd1 / gtd2, fmt=format_td_ratio),
        '(gtd_1/gtd_2)²': safe(lambda: (gtd1 / gtd2) ** 2),
        '*1 - (gtd_1/gtd_2)²': safe(lambda: Decimal('1') - (gtd1 / gtd2) ** 2, fmt=format_td_ratio),
        '*k_m=m_1/m_2': safe(lambda: m1 / m2),
        '(m_1/m_2)^(1/3)': safe(lambda: (m1 / m2) ** (Decimal('1') / Decimal('3'))),
        '*k_r=r_1/r_2': safe(lambda: r1 / r2),
        'sqrt(1 - D_2/D_1)': safe(lambda: (Decimal('1') - (m2 * r1) / (m1 * r2)).sqrt(), fmt=format_td_ratio),
        'sqrt(1 - r_1/r_2)': safe(lambda: (Decimal('1') - r1 / r2).sqrt(), fmt=format_td_ratio),
    }


PROPERTY_KEYS = [
    'm_1 (kg)',
    'm_2 (kg)',
    'r_1 (m)',
    'r_2 (m)',
    'I_1 (kg·m²)',
    'I_2 (kg·m²)',
    'D_1 (kg/m)',
    'D_2 (kg/m)',
    'D_1_norm',
    'D_2_norm',
    'r_s_1 (m)',
    'r_s_2 (m)',
    'gtd_1',
    'gtd_2',
]

RATIO_KEYS = [
    'I_1/I_2',
    '(I_1/I_2)^(1/5)',
    'D_2/D_1',
    'gtd_1/gtd_2',
    '(gtd_1/gtd_2)²',
    '*1 - (gtd_1/gtd_2)²',
    '*k_m=m_1/m_2',
    '(m_1/m_2)^(1/3)',
    '*k_r=r_1/r_2',
    'sqrt(1 - D_2/D_1)',
    'sqrt(1 - r_1/r_2)',
]

ROW_KEYS = PROPERTY_KEYS + RATIO_KEYS


def main():
    input_file = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_INPUT_FILE

    with open(input_file, newline='') as f:
        reader = csv.DictReader(f)
        pairs = list(reader)

    if not pairs:
        print(f"No pairs found in {input_file}")
        return

    pair_data = []  # list of (pair_id, row_dict)
    for p in pairs:
        sys_a_radius = resolve_radius_token(
            p['sys_a_radius'], p['sys_a_mass'], p['sys_b_mass'])
        sys_b_radius = resolve_radius_token(
            p['sys_b_radius'], p['sys_a_mass'], p['sys_b_mass'])
        row = compute_row(
            sys_a_radius, p['sys_a_mass'],
            sys_b_radius, p['sys_b_mass']
        )
        pair_data.append((p['pair_id'], row))

    # Build two transposed markdown tables (properties, then ratios):
    # columns = pair labels (across the top)
    # rows = metrics (down the side)
    # Only the first (metric_description) column is padded to a fixed width.
    first_col_header = 'metric_description'
    all_keys = PROPERTY_KEYS + RATIO_KEYS
    first_col_width = max(len(first_col_header), *(len(k) for k in all_keys))

    headers = [first_col_header] + [pid for pid, _ in pair_data]

    def format_row(first_cell, rest_cells):
        return '| ' + first_cell.ljust(first_col_width) + ' | ' + ' | '.join(rest_cells) + ' |'

    separator = ('|' + '-' * (first_col_width + 2)
                 + '|' + '|'.join(['---'] * (len(headers) - 1)) + '|')

    def build_table(keys):
        lines = [format_row(headers[0], headers[1:]), separator]
        for key in keys:
            cells = [row[key] for _, row in pair_data]
            lines.append(format_row(key, cells))
        return '\n'.join(lines)

    md = build_table(PROPERTY_KEYS) + '\n\n' + build_table(RATIO_KEYS) + '\n'

    with open(OUTPUT_FILE, 'w') as f:
        f.write(md)

    print(md)


if __name__ == '__main__':
    main()
