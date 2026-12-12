import numpy as np
def effect(paths):
    # paths: every route from the input to the output,
    #        each a list of its stages' rates, in order
    # return how much the output moves per 1 unit of nudge at the input
    sum_prod = 0
    for path in paths:
        prod = 1
        for num in path:
            prod *= num
        sum_prod += prod

    return sum_prod
        