def chance_shared(people, days):
    # people: how many people are in the room
    # days: how many equally likely birthdays there are (365 on Earth)
    # return the chance, from 0 to 1, that at least two of them share a birthday
    combinations = days ** people
    chance_not_equal = 1

    for p in range(days, days-people, -1):
        chance_not_equal *= p

    return 1 - (chance_not_equal/combinations)