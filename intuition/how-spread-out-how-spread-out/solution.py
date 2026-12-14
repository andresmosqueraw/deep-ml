import numpy as np

def spread(values):
    # values: a list of numbers
    # return how spread out they are (0 if all the same)
    mean = np.mean(values)
    substract_mean = values - mean
    square_values = substract_mean**2
    sum_squares = np.sum(square_values)
    variance = sum_squares / len(values)
    return np.sqrt(variance)
    # answer = 0
    # for v in values:
    #     if v > mean:
    #         answer += v
    #     elif v < mean:
    #         answer -= v
    # return answer