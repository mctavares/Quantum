# Deutsch's Algorithm in NumPy (Part 1: Quantum Basis States)

A pure NumPy implementation exploring the foundational linear algebra behind Deutsch's Algorithm without using high-level quantum computing frameworks (like Qiskit or Cirq).

## Overview

This initial script establishes the fundamental single-qubit and two-qubit quantum state vectors required to set up the input registers for Deutsch's Algorithm. Using `numpy` and `numpy.linalg`, it constructs computational and Hadamard basis states, forms composite multi-qubit states via the Kronecker product, and verifies state normalization.

## Concepts Covered

* **Computational Basis States ($\vert{}0\rangle, \vert{}1\rangle$):** Represented as 2 × 1 complex column vectors.
* **Hadamard / Superposition Basis States ($\vert{}+\rangle, \vert{}-\rangle$):** Created via linear combinations of $\vert{}0\rangle$ and $\vert{}1\rangle$.
* **Tensor Products (`np.kron`):** Used to combine independent single-qubit states into a two-qubit Hilbert space ($\vert{}01\rangle$ and $\vert{}+-\rangle$).
* **State Normalization (`np.linalg.norm`):** Verifies that the Euclidean (L²) norm of the resulting state vectors equals 1.0.


## Setup & Installation

**Run create_venv.sh**

```bash
chmod u+x create_venv.sh
./create_venv.sh 
source .venv/bin/activate
```

## Usage

Run the script directly with Python:

```bash
python3 main.py
```


### Expected Output

```text
|0> = [1. 0.]
|1> = [0. 1.]
|01> = [0. 1. 0. 0.]
|01> is normalized: True
|+> = [0.70710678 0.70710678]
|-> = [ 0.70710678 -0.70710678]
|+-> = [ 0.5 -0.5  0.5 -0.5]
|+-> is normalized: True
```
