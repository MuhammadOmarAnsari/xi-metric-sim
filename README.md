# xi-metric-sim

A working note and a toy simulation for a combinatorial network-stability model.

The note defines a stability score, Xi, over the 877 partitions of a 7-element set
(the Bell number B7) and describes an AUROC test that would falsify the idea. The
test has not been run.

This is a toy model, not a proven theory of consciousness. The simulation here is
synthetic. It does not reproduce the EEG/fMRI protocol described in the note.

## What is here

- `paper/xi-metric-falsifiable-framework-v2.2.pdf` — the 12-page working note
- `paper/xi-metric-falsifiable-framework.tex` — LaTeX source
- `sim/partition_lattice.py` — enumerates the 877 partitions and checks B7, S(7,k), and mu(0,1)
- `sim/xi_toy.py` — 877-node double-well toy network; computes Xi and plots the sweep
- `sim/figures/xi_bifurcation.png` — output of the toy simulation

## Run the checks

```bash
pip install -r sim/requirements.txt
python sim/partition_lattice.py
python sim/xi_toy.py
```

`partition_lattice.py` prints:

```
partitions = 877  (B_7 = 877)
S(7, 4) = 350
mu(0, 1) = 720
```

`xi_toy.py` prints the order parameter and Xi for each value of the control
parameter, then writes `sim/figures/xi_bifurcation.png`.

## What the correction changed

Version 2.2 fixes the combinatorial identification of 877. It is the Bell number
B7, the number of partitions of a 7-element set, not the number of antichains in
the partition lattice. The width fact (largest antichain = S(7,4) = 350) and the
Möbius value (mu(0,1) = +720) are also corrected.

## What this is not

- Not empirical evidence.
- Not a proven theory of consciousness.
- Not the EEG/fMRI experiment described in the note.

## License

Code: MIT. Note: CC BY 4.0.

## How this was built

I designed the model. The note and the toy simulation were implemented with AI
assistance and checked against the counts in the note.

If you find an error, open an issue.
