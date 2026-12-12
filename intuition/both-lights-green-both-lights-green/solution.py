def chance_both(log):
    # log: a list of days, each [first_green, second_green]: 1 if that light was green that day, 0 if not
    # return the chance that both lights are green on a day
    total = len(log)
    green_both = 0
    for l1, l2 in log:
        if l1 == 1 and l2 == 1:
            green_both += 1
    
    return green_both / total
