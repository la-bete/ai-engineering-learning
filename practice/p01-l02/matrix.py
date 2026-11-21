# Phase 1, Lesson 2: Vectors, Matrices & Operations, Build it.
# A Matrix class from scratch (no libraries).


class Matrix:
    def __init__(self, data):
        self.data = [list(row) for row in data]
        self.rows = len(self.data)
        self.cols = len(self.data[0])
        self.shape = (self.rows, self.cols)

    def __add__(self, other):
        return Matrix([
            [self.data[i][j] + other.data[i][j] for j in range(self.cols)]
            for i in range(self.rows)
        ])

    def matmul(self, other):
        if self.cols != other.rows:
            raise ValueError(f"Cannot multiply {self.shape} by {other.shape}: {self.cols} != {other.rows}")
        return Matrix([
            [
                sum(self.data[i][k] * other.data[k][j] for k in range(self.cols))
                for j in range(other.cols)
            ]
            for i in range(self.rows)
        ])

    def transpose(self):
        return Matrix([
            [self.data[j][i] for j in range(self.rows)]
            for i in range(self.cols)
        ])

    @staticmethod
    def identity(n):
        return Matrix([[1 if i == j else 0 for j in range(n)] for i in range(n)])

    def determinant(self):  # 2x2 case
        return self.data[0][0] * self.data[1][1] - self.data[0][1] * self.data[1][0]

    def inverse_2x2(self):
        det = self.determinant()
        if det == 0:
            raise ValueError("Matrix is singular, no inverse exists")
        return Matrix([
            [ self.data[1][1] / det, -self.data[0][1] / det],
            [-self.data[1][0] / det,  self.data[0][0] / det],
        ])


if __name__ == "__main__":
    A = Matrix([[1, 2], [3, 4]])
    B = Matrix([[5, 6], [7, 8]])
    print("A @ B    =", A.matmul(B).data)
    print("A^T      =", A.transpose().data)
    print("det(A)   =", A.determinant())
    print("A^-1     =", A.inverse_2x2().data)
    print("A @ A^-1 =", A.matmul(A.inverse_2x2()).data)
    print("I(2)     =", Matrix.identity(2).data)

    try:
        Matrix([[1, 2], [2, 4]]).inverse_2x2()
    except ValueError as e:
        print("[[1,2],[2,4]] inverse ->", e)
