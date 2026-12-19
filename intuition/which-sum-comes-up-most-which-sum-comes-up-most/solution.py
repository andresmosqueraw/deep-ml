def chance_of_total(total, sides_a, sides_b):
    # total: the sum the two dice should add up to
    # sides_a, sides_b: how many faces each die has (6 for an ordinary die), numbered from 1
    # return the chance that one roll of the two dice adds up to total
    ways = max(0, min(sides_a, total-1) - max(1, total-sides_b) + 1)
    return ways / (sides_a*sides_b)