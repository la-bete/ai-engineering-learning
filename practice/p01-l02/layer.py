# Phase 1, Lesson 2, Build it, step 3: one dense layer, relu(W @ x + b),
# using only the from-scratch Matrix class.
from matrix import Matrix

x = Matrix([[0.5], [0.8], [0.2]])          # input, (3 x 1)
W = Matrix([[ 0.2, -0.5,  1.0],
            [-0.3,  0.4,  0.1]])           # weights, (2 x 3)
b = Matrix([[0.1], [0.1]])                 # bias, (2 x 1)


def relu(m):
    return Matrix([[max(0, v) for v in row] for row in m.data])


pre = W.matmul(x) + b
out = relu(pre)
print(f"W {W.shape} @ x {x.shape} + b {b.shape} -> out {out.shape}")
print("before relu:", [round(r[0], 4) for r in pre.data])
print("after relu: ", [round(r[0], 4) for r in out.data])
