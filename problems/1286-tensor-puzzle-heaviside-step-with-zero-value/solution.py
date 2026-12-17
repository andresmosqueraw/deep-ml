import numpy as np

def heaviside(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Element-wise heaviside with zero-value b."""
    # Your code here
    output = np.zeros(a.shape[0])
    for i, v in enumerate(a):
        if v == 0:
            output[i] = b[i]
        elif v > 0:
            output[i] = 1
    
    return output