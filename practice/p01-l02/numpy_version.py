# Phase 1, Lesson 2, Use it: the same operations with NumPy.
import numpy as np

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print("A * B (element-wise) =\n", A * B)
print("A @ B (matrix multiply) =\n", A @ B)
print("A^T =\n", A.T)
print("det(A) =", np.linalg.det(A))
print("A^-1 =\n", np.linalg.inv(A))

# The same dense layer as layer.py, in one line.
x = np.array([[0.5], [0.8], [0.2]])
W = np.array([[0.2, -0.5, 1.0], [-0.3, 0.4, 0.1]])
b = np.array([[0.1], [0.1]])
print("relu(W @ x + b) =", np.maximum(0, W @ x + b).ravel())

# Broadcasting: a (2,3) batch plus a (3,) bias.
print("broadcast add =\n", np.array([[1, 2, 3], [4, 5, 6]]) + np.array([10, 20, 30]))

# The shape check you wrote by hand.
try:
    np.ones((2, 3)) @ np.ones((2, 3))
except ValueError as e:
    print("bad matmul ->", e)

# Broadcasting refusing a mismatched bias.
try:
    np.ones((4, 3)) + np.array([10, 20])
except ValueError as e:
    print("bad broadcast ->", e)
