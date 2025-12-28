import numpy as np
from scipy.linalg import lu, inv

A = np.array([
    [4, 3],
    [6, 3]
])

# LU-разложение
P, L, U = lu(A)

print("L matrix:")
print(L)

print("U matrix:")
print(U)

# Обратная матрица
A_inv = inv(A)
print("Inverse matrix:")
print(A_inv)
