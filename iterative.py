import numpy as np

A = np.array([
    [4, 3],
    [6, 3]
], dtype=float)

n = A.shape[0]
I = np.eye(n)

# начальное приближение
X = A.T / (np.linalg.norm(A) ** 2)

# итерации
for i in range(10):
    X = X @ (2 * I - A @ X)

print("Inverse matrix (iterative):")
print(X)
