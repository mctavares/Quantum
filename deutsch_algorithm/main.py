import numpy as np

ket_0 = np.array([[1], [0]], dtype=complex)
ket_1 = np.array([[0], [1]], dtype=complex)

print(f"|0> = {np.real_if_close(ket_0).flatten()}")
print(f"|1> = {np.real_if_close(ket_1).flatten()}")

ket_01 = np.kron(ket_0, ket_1)

print(f"|01> = {np.real_if_close(ket_01).flatten()}")

print(f"|01> is normalized: {np.isclose(np.linalg.norm(ket_01), 1.0)}")

ket_plus = (ket_0 + ket_1) / np.sqrt(2)

print(f"|+> = {np.real_if_close(ket_plus).flatten()}")

ket_minus = (ket_0 - ket_1) / np.sqrt(2)

print(f"|-> = {np.real_if_close(ket_minus).flatten()}")

ket_plus_minus = np.kron(ket_plus, ket_minus)

print(f"|+-> = {np.real_if_close(ket_plus_minus).flatten()}")

print(f"|+-> is normalized: {np.isclose(np.linalg.norm(ket_plus_minus), 1.0)}")
