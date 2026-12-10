import numpy as np
def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.

    a=np.asarray(a)
    b=np.asarray(b)
    y=a.shape[1]
    p=b.shape[0]
    
    if(y!=p):
        return -1
    
    return np.dot(a,b).tolist()

    pass