import numpy as np

A = np.array([
    [2, 1],
    [1, 2]
], dtype=float)

x = np.array([1, 1], dtype=float)

for i in range(10):
    x = A @ x
    x = x / np.linalg.norm(x)

eigenvalue = x @ (A @ x)

print("Eigenvalue:")
print(eigenvalue)

print("Eigenvector:")
print(x)
