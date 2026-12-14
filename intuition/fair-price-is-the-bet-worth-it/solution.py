def fair_price(payouts, chances):
    # payouts: what each outcome pays, e.g. [100, 0]
    # chances: how likely each outcome is, e.g. [0.1, 0.9] (they add up to 1)
    # return what is fair to pay to play once
    answer = 0
    for p, c in zip(payouts, chances):
        answer += p * c
    return answer
