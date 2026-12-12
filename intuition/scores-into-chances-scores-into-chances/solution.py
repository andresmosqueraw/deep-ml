import numpy as np

def chances(scores):
    # scores: one number per option, any size, can be negative
    # return one chance per option
    exps = np.exp(scores)
    sum_exps = sum(exps)
    return exps / sum_exps
