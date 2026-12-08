# Phase 1, Lesson 3: Matrix Transformations & Eigenvalues.
# Build simple 2D transformation matrices from scratch.
import math


def rotation_2d(theta):
    c, s = math.cos(theta), math.sin(theta)
    return [[c, -s], [s, c]]


def scaling_2d(sx, sy):
    return [[sx, 0], [0, sy]]


def shearing_2d(kx, ky):
    return [[1, kx], [ky, 1]]


def mat_vec_mul(matrix, vector):
    return [
        sum(matrix[i][j] * vector[j] for j in range(len(vector)))
        for i in range(len(matrix))
    ]


def mat_mul(a, b):
    rows_a, cols_b = len(a), len(b[0])
    cols_a = len(a[0])
    return [
        [sum(a[i][k] * b[k][j] for k in range(cols_a)) for j in range(cols_b)]
        for i in range(rows_a)
    ]


print("shearing_2d(1, 0) ->", shearing_2d(1, 0))

point = [1.0, 1.0]
sheared = mat_vec_mul(shearing_2d(1, 0), point)
print(f"Shear (1,1) kx=1 -> ({sheared[0]:.1f}, {sheared[1]:.1f})")

angle = math.pi / 2
point = [1.0, 0.0]
rotated = mat_vec_mul(rotation_2d(angle), point)
print(f"Rotate (1,0) by 90 deg -> ({rotated[0]:.1f}, {rotated[1]:.1f})")

R = rotation_2d(math.pi / 2)
S = scaling_2d(2, 0.5)
rotate_then_scale = mat_mul(S, R)
scale_then_rotate = mat_mul(R, S)
point = [1.0, 0.0]
result1 = mat_vec_mul(rotate_then_scale, point)
result2 = mat_vec_mul(scale_then_rotate, point)
print(f"Rotate then scale -> ({result1[0]:.2f}, {result1[1]:.2f})")
print(f"Scale then rotate -> ({result2[0]:.2f}, {result2[1]:.2f})")


def eigenvalues_2x2(matrix):
    a, b = matrix[0]
    c, d = matrix[1]
    trace = a + d
    det = a * d - b * c
    discriminant = trace**2 - 4 * det
    if discriminant < 0:
        real = trace / 2
        imag = (-discriminant) ** 0.5 / 2
        return (complex(real, imag), complex(real, -imag))
    sqrt_disc = discriminant**0.5
    return ((trace + sqrt_disc) / 2, (trace - sqrt_disc) / 2)


A = [[2, 1], [1, 2]]
values = eigenvalues_2x2(A)
print("Eigenvalues of A ->", values)
