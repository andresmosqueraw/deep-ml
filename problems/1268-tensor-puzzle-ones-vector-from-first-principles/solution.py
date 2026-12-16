import numpy as np

def ones(n: int) -> np.ndarray:
    """Return a length-n float vector of ones without calling np.ones."""
    # Your code here
    asc = np.arange(1, n+1)
    one_more = np.arange(2, n+2)
    return one_more - asc