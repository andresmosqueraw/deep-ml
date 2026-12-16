import numpy as np

def row_normalize(counts: list[list[float]]) -> list[list[float]]:
    """Convert a count matrix into a row-stochastic probability matrix."""
    for row in counts:
        mean = sum(row)
        if mean != 0:
            for i in range(len(row)):
                row[i] /= mean
    
    return counts