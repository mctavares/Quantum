import numpy as np

# Define single-qubit computational basis states as 2x1 complex column vectors.
# Using dtype=complex ensures the vectors reside in a complex Hilbert space,
# allowing for complex phase operations later without type-casting issues.
ket_0 = np.array([[1], [0]], dtype=complex)
ket_1 = np.array([[0], [1]], dtype=complex)

# np.real_if_close: Strips negligible imaginary parts (e.g., 0j) for cleaner console output.
# .flatten(): Converts the 2D column vector (shape (2, 1)) into a 1D array (shape (2,))
# so it prints on a single horizontal line rather than stacked vertically.
print(f"|0> = {np.real_if_close(ket_0).flatten()}")
print(f"|1> = {np.real_if_close(ket_1).flatten()}")

# np.kron: Computes the Kronecker product, which is the matrix representation of the
# quantum tensor product (|0> ⊗ |1>) used to combine independent qubits into a joint state.
ket_01 = np.kron(ket_0, ket_1)

print(f"|01> = {np.real_if_close(ket_01).flatten()}")

# np.linalg.norm: Calculates the Euclidean (L2) norm of the state vector.
# np.isclose: Safely checks equality against 1.0 within floating-point precision tolerance,
# avoiding false negatives caused by tiny rounding errors (like 0.9999999999999999).
print(f"|01> is normalized: {np.isclose(np.linalg.norm(ket_01), 1.0)}")

# Construct Hadamard (superposition) basis states via linear combination
ket_plus = (ket_0 + ket_1) / np.sqrt(2)
print(f"|+> = {np.real_if_close(ket_plus).flatten()}")

ket_minus = (ket_0 - ket_1) / np.sqrt(2)
print(f"|-> = {np.real_if_close(ket_minus).flatten()}")

# Form the two-qubit superposition state |+> ⊗ |-> using the Kronecker product
ket_plus_minus = np.kron(ket_plus, ket_minus)

print(f"|+-> = {np.real_if_close(ket_plus_minus).flatten()}")
print(f"|+-> is normalized: {np.isclose(np.linalg.norm(ket_plus_minus), 1.0)}")
