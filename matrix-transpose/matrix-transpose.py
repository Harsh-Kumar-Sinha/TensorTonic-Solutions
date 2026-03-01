import numpy as np

def matrix_transpose(A):
    """
    Return the transpose of matrix A (swap rows and columns).
    """
    # Write code here
    arr = np.array(A)
    m,n = arr.shape
    B = np.zeros((n,m))

    for i in range(m):
        for j in range(n):
            B[j][i] = A[i][j]
    
    return B
