def label_encode_ordinal(values: list, order: list) -> list:
    """
    Encode ordinal categorical values to integers based on specified order.
    
    Args:
        values: List of categorical values to encode
        order: List specifying the order of categories from lowest (0) to highest
    
    Returns:
        List of integers representing the encoded values
    """
    dict_order = {}
    for i, o in enumerate(order):
        dict_order[o] = i
    
    answer = []
    for v in values:
        if v in dict_order:
            answer.append(dict_order[v])
        else:
            answer.append(-1)
    
    return answer