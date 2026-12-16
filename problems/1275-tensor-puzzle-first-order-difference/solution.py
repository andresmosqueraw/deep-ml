import numpy as np

def diff(a: np.ndarray) -> np.ndarray:
    """out[0]=a[0]; out[i]=a[i]-a[i-1] for i>0."""
    # Your code here
    for i in range(len(a)-1, 0, -1):
        a[i] = a[i] - a[i-1]
    
    return a