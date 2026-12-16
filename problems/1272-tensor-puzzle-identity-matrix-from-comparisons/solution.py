import numpy as np

def eye(n: int) -> np.ndarray:
    """n x n identity matrix without np.eye."""
    # Your code here
    matrix = np.zeros((n, n))
    for i in range(n):
        matrix[i][i] = 1
    return matrix