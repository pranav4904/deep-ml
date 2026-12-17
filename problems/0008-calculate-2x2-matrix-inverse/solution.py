import numpy as np
def inverse_2x2(matrix: list[list[float]]) -> list[list[float]] | None:
    # Your code here
    matrix=np.asarray(matrix)
    n,m=matrix.shape

    det=(matrix[0,0]*matrix[1,1])-(matrix[0,1]*matrix[1,0])
    if det==0:
        return None

    res=np.zeros((n,m))
    res[0,0]=(1/det)*matrix[1,1]
    res[0,1]=(1/det)*-1*matrix[0,1]
    res[1,0]=(1/det)*-1*matrix[1,0]
    res[1,1]=(1/det)*matrix[0,0]

    return res.tolist()

