import numpy as np

def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    # Your code here

    matrix=np.asarray(matrix)
    n,m=matrix.shape
    for i in range(n):
        for j in range(m):
            matrix[i,j]=matrix[i,j]*scalar

    return matrix.tolist()
    