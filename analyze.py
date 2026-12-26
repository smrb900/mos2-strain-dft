'''Analyze previously reported MoS2 strain-gap observations.'''
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def load(path):
    with open(path, newline='', encoding='utf-8') as file:
        values = [(float(r['strain_percent']), float(r['bandgap_ev']))
                  for r in csv.DictReader(file)]
    if not values or any(not math.isfinite(s) or not math.isfinite(g) or g < 0 for s,g in values):
        raise ValueError('Expected finite strain and nonnegative gaps')
    values.sort()
    if len({s for s,_ in values}) != len(values) or 0 not in dict(values):
        raise ValueError('Expected unique strain values and a zero-strain reference')
    return values

def relative_change(values, strain):
    lookup = dict(values)
    return 100 * (lookup[strain] / lookup[0] - 1)

def plot(values, target):
    # Fixed labeled axes make plotted values directly comparable.
    x = lambda s: 78 + (s + 3) / 6 * 540
    y = lambda g: 350 - g / 2 * 286
    lines = ['<svg xmlns="http://www.w3.org/2000/svg" width="696" height="420" viewBox="0 0 696 420">',
             '<rect width="696" height="420" rx="12" fill="#ffffff"/>',
             '<g font-family="Arial,sans-serif" fill="#14283c">',
             '<text x="30" y="33" font-size="20" font-weight="bold">MoS₂: strain-dependent DFT band gap</text>']
    for i in range(5):
        g = i * 0.5
        lines.extend([f'<path d="M78 {y(g)} H618" stroke="#e4eaf0"/>',
                      f'<text x="64" y="{y(g)+5}" text-anchor="end" font-size="13">{g:.1f}</text>'])
    lines += ['<path d="M78 64 V350 H618" stroke="#344b63" fill="none" stroke-width="1.5"/>']
    for s in range(-3,4):
        lines.append(f'<text x="{x(s)}" y="374" text-anchor="middle" font-size="13">{s:+d}</text>')
    points = ' '.join(f'{x(s):.2f},{y(g):.2f}' for s,g in values)
    lines += [f'<polyline points="{points}" fill="none" stroke="#147d84" stroke-width="3.5"/>']
    for s,g in values:
        lines += [f'<circle cx="{x(s)}" cy="{y(g)}" r="5" fill="#147d84" stroke="white" stroke-width="1.5"/>',
                  f'<text x="{x(s)}" y="{y(g)-12}" text-anchor="middle" font-size="12">{g:.4f}</text>']
    lines += ['<text x="348" y="402" font-size="14" text-anchor="middle">Biaxial strain (%)</text>',
              '<text transform="translate(20 207) rotate(-90)" text-anchor="middle" font-size="14">Band gap (eV)</text>','</g></svg>']
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text('\n'.join(lines), encoding='utf-8')

def main():
    values = load(ROOT/'data/strain_bandgap.csv')
    plot(values, ROOT/'results/bandgap.svg')
    print(f'Zero-strain gap: {dict(values)[0]:.4f} eV')
    print(f'Change at +3%: {relative_change(values, 3):+.2f}%')
    print('Monotonic decrease:', all(b[1] < a[1] for a,b in zip(values,values[1:])))

if __name__ == '__main__':
    main()
