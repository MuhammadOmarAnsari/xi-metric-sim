# xi-metric-sim

A working note, a formal technical report, and a toy simulation for a
combinatorial network-stability model.

The note defines a stability score, Xi, over the 877 partitions of a 7-element set
(the Bell number B7) and describes an AUROC test that would falsify the idea. The
test has not been run.

This is a toy model, not a proven theory of consciousness. The simulation here is
synthetic. It does not reproduce the EEG/fMRI protocol described in the note.

## What is here

- `paper/xi-metric-877-technical-report.pdf`: the 18-page formal technical report
- `paper/xi-metric-877-technical-report.tex`: formal report LaTeX source
- `paper/report-style.sty`: shared report style
- `paper/xi-metric-falsifiable-framework-v2.3.pdf`: the 15-page working note
- `paper/xi-metric-falsifiable-framework-v2.2.pdf`: previous revision, kept for history
- `paper/xi-metric-falsifiable-framework.tex`: v2.3 LaTeX source
- `paper/figures/xi_bifurcation_light.png`: figure used in both editions
- `sim/partition_lattice.py`: enumerates the 877 partitions and checks B7, S(7,k), and mu(0,1)
- `sim/xi_toy.py`: 877-node double-well toy network; computes Xi and plots the sweep
- `sim/figures/xi_bifurcation.png`: dark figure for the site
- `sim/figures/xi_bifurcation_light.png`: light figure for the paper

## Run the checks

```bash
pip install -r sim/requirements.txt
python sim/partition_lattice.py
python sim/xi_toy.py
python sim/xi_toy.py --paper
```

`partition_lattice.py` prints:

```
partitions = 877  (B_7 = 877)
S(7, 4) = 350
mu(0, 1) = 720
```

`xi_toy.py` prints the order parameter and Xi for each value of the control
parameter, then writes `sim/figures/xi_bifurcation.png`.

## What changed

Version 2.2 fixed the combinatorial identification of 877. It is the Bell number
B7, the number of partitions of a 7-element set, not the number of antichains in
the partition lattice. The width fact (largest antichain = S(7,4) = 350) and the
Möbius value (mu(0,1) = +720) are also corrected.

Version 2.3 adds a status and scope box, an abstract, a notation table, a
partition-lattice figure, references, and a synthetic 877-node toy simulation
section. It also reframes the seven-parameter selection and the 877-parcel
mapping, and adds statistical caveats to the AUROC protocol.

The formal edition (`xi-metric-877-technical-report.pdf`, 18 pages) keeps the
v2.3 claims and adds a related-work section, formal appendices for the Bell,
width, and Möbius facts, a toy-simulation parameter table, AUROC interval and
repeated-measures notes, and a threats-to-validity section. It is a technical
report, not a peer-reviewed paper.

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
