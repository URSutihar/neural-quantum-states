# Neural Quantum States: transverse-field Ising model

Reproduction of Carleo & Troyer, *Solving the quantum many-body problem with artificial neural networks* (Science 2017, [arXiv:1606.02318](https://arxiv.org/abs/1606.02318)).

A restricted Boltzmann machine (RBM) wavefunction is trained with variational Monte Carlo to represent the ground state of the transverse-field Ising model. On a 10-spin chain it matches exact diagonalisation with **0.9993 fidelity**.

| File | What it does |
|---|---|
| `VMC.ipynb` | Variational Monte Carlo with an RBM ansatz |
| `netket_version.py` | Same model in NetKet / JAX |
| `3_site-ED.py` | Exact diagonalisation baseline for a small chain |

Undergraduate research (UROP) at SUTD, supervised by Assoc Prof Dario Poletti. Work in progress.
