"""
Compare pairs of uniform spheres.

Reads pairs from pair_inputs.csv. For each pair, instantiates two
UniformSphere objects, designates 'small' and 'big' by moment of inertia
(small = smaller moment of inertia), retrieves values from the spheres,
computes a row of comparison values, and writes the result as a markdown
table to pair_comparisons.md (and prints it to stdout).

All ratios are oriented small / big, in that order, throughout.
"""

import csv
from decimal import Decimal, getcontext
from uniform_sphere import UniformSphere

getcontext().prec = 50

INPUT_FILE = 'pair_inputs.csv'
OUTPUT_FILE = 'pair_comparisons.md'

DEGERLIA_CONSTANT = Decimal('6.73295e26')


def format_full(value):
    """Format Decimal in full-precision scientific E notation."""
    return f"{Decimal(value):E}"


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


def compute_row(sys_a_radius, sys_a_mass, sys_b_radius, sys_b_mass):
    """Build the dict of column values for one pair."""
    a = UniformSphere(sys_a_radius, sys_a_mass)
    b = UniformSphere(sys_b_radius, sys_b_mass)

    Ia = a._properties['moment_of_inertia']
    Ib = b._properties['moment_of_inertia']
    tda = a._properties['gravitational_time_dilation']
    tdb = b._properties['gravitational_time_dilation']

    # Designate small/big by moment of inertia
    if Ia <= Ib:
        small_sphere, big_sphere = a, b
        I_small, I_big = Ia, Ib
        td_small, td_big = tda, tdb
    else:
        small_sphere, big_sphere = b, a
        I_small, I_big = Ib, Ia
        td_small, td_big = tdb, tda

    m_small = small_sphere.mass
    r_small = small_sphere.radius
    m_big = big_sphere.mass
    r_big = big_sphere.radius

    I_ratio = I_small / I_big
    I_ratio_fifth = I_ratio ** (Decimal('1') / Decimal('5'))
    cross = (m_small * r_big) / (m_big * r_small)
    cross_div = cross / DEGERLIA_CONSTANT
    td_ratio = td_small / td_big
    m_ratio = m_small / m_big
    m_ratio_cube = m_ratio ** (Decimal('1') / Decimal('3'))
    r_ratio = r_small / r_big

    return {
        'm_small (kg)': format_full(m_small),
        'r_small (m)': format_full(r_small),
        'm_big (kg)': format_full(m_big),
        'r_big (m)': format_full(r_big),
        'I_s/I_b': format_full(I_ratio),
        '(I_s/I_b)^(1/5)': format_full(I_ratio_fifth),
        '(m_s*r_b)/(m_b*r_s)': format_full(cross),
        '(...) / 6.73295e26': format_full(cross_div),
        'td_s/td_b': format_td_ratio(td_ratio),
        'm_s/m_b': format_full(m_ratio),
        '(m_s/m_b)^(1/3)': format_full(m_ratio_cube),
        'r_s/r_b': format_full(r_ratio),
    }


ROW_KEYS = [
    'm_small (kg)',
    'r_small (m)',
    'm_big (kg)',
    'r_big (m)',
    'I_s/I_b',
    '(I_s/I_b)^(1/5)',
    'D_s/D_b',
    'D_s/D_b/D_crit',
    'gtd_s/gtd_b',
    'm_s/m_b',
    '(m_s/m_b)^(1/3)',
    'r_s/r_b',
]


def main():
    with open(INPUT_FILE, newline='') as f:
        reader = csv.DictReader(f)
        pairs = list(reader)

    if not pairs:
        print(f"No pairs found in {INPUT_FILE}")
        return

    pair_data = []  # list of (pair_id, row_dict)
    for p in pairs:
        row = compute_row(
            p['sys_a_radius'], p['sys_a_mass'],
            p['sys_b_radius'], p['sys_b_mass']
        )
        pair_data.append((p['pair_id'], row))

    # Build transposed markdown table:
    # columns = pair labels (across the top)
    # rows = metrics (down the side)
    headers = ['metric'] + [pid for pid, _ in pair_data]
    lines = ['| ' + ' | '.join(headers) + ' |',
             '|' + '|'.join(['---'] * len(headers)) + '|']
    for key in ROW_KEYS:
        cells = [row[key] for _, row in pair_data]
        lines.append('| ' + key + ' | ' + ' | '.join(cells) + ' |')

    md = '\n'.join(lines) + '\n'

    with open(OUTPUT_FILE, 'w') as f:
        f.write(md)

    print(md)


if __name__ == '__main__':
    main()
