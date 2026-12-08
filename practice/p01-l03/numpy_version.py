# Phase 1, Lesson 3, Use it: eigenvalues and eigendecomposition with NumPy.
import numpy as np

A = np.array([[2, 1], [1, 2]], dtype=float)
eigenvalues, eigenvectors = np.linalg.eig(A)
print(f"Eigenvalues: {eigenvalues}")
print(f"Eigenvectors (columns):\n{eigenvectors}")

B = np.array([[3, 1], [0, 2]], dtype=float)
vals, V = np.linalg.eig(B)
D = np.diag(vals)
print(f"\nB eigenvalues: {vals}")
print(f"V @ D @ V^-1 =\n{V @ D @ np.linalg.inv(V)}")
