def encode(color, all_colors):
    # color: one of all_colors, e.g. "green"
    # all_colors: every color there is, e.g. ["red", "green", "blue"]
    # return a list of numbers for this color
    answer = [0] * len(all_colors)
    dict_color = {}
    for i, c in enumerate(all_colors):
        dict_color[c] = i
    index = dict_color[color]
    answer[index] += 1
    return answer