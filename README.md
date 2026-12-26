# Strain-dependent band gap of monolayer MoS₂

A computational materials project examining how biaxial strain changes the electronic band gap of monolayer molybdenum disulfide.

## Research question

How does the calculated gap evolve as the lattice is compressed or stretched relative to the relaxed structure?

## Method and reported results

The earlier study used density functional theory (DFT) in Quantum ESPRESSO, a 12 × 12 × 1 k-point mesh, an 80 Ry wavefunction cutoff, and a Γ–K–M–Γ band path. The cell used a nominal 3.223 Å in-plane lattice constant and 18 Å out-of-plane repeat distance.

The seven calculated gaps are transcribed from the author's prior engineering-portfolio summary, not newly computed by this repository.

![Calculated gap versus strain](results/bandgap.svg)

| Biaxial strain (%) | Calculated band gap (eV) |
|---:|---:|
| -3 | 1.7773 |
| -2 | 1.5847 |
| -1 | 1.4098 |
| 0 | 1.2465 |
| +1 | 1.0946 |
| +2 | 0.9527 |
| +3 | 0.8172 |

The gap decreases monotonically over this sampled range. Relative to the unstrained case, the +3% result is approximately 34% smaller. These are calculated values, not experimentally measured optical gaps.

## Reproduce the analysis

Requires Python 3.10+ (standard library only).

```bash
python analyze.py
python -m unittest discover -s tests
```

The script reads `data/strain_bandgap.csv`, validates the seven observations, computes the change relative to 0%, and regenerates `results/bandgap.svg`.

## Scope

This public version is a standalone post-processing implementation and summary. The original simulation inputs, pseudopotentials, raw outputs, and university materials are not included. It does not rerun DFT, and numerical convergence, exchange-correlation dependence, and spin-orbit effects have not been revalidated here.

Author: Samir Bayramzada — University of Washington, Materials Science & Engineering.
