import math

def chances(scores):
    # scores: one number per option, can be huge or very negative
    # return one chance per option, adding up to 1
    max_score = max(scores)
    exps = [math.exp(s-max_score) for s in scores]
    sum_e = sum(exps)
    return [e / sum_e for e in exps]
