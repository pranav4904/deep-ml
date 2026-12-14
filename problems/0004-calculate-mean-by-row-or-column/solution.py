import numpy as np

def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:

    matrix=np.asarray(matrix)
    x,y=matrix.shape
    
    if(mode=='column'):
        means=np.zeros(y)
        for i in range(y):
            mean=0
            for j in range(x):
                mean+=matrix[j][i]
            mean=mean/x
            means[i]=mean
    
    else:
        means=np.zeros(x)
        for i in range(x):
            mean=0
            for j in range(y):
                mean+=matrix[i][j]
            mean=mean/y
            means[i]=mean

    return means