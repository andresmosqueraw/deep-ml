def label_encode_ordinal(values: list, order: list) -> list:
    """
    Encode ordinal categorical values to integers based on specified order.
    
    Args:
        values: List of categorical values to encode
        order: List specifying the order of categories from lowest (0) to highest
    
    Returns:
        List of integers representing the encoded values
    """
    order_dict = {}
    for i, num in enumerate(order):
        order_dict[num] = i

    answer = []
    for v in values:
        if v in order_dict:
            answer.append(order_dict[v])
        else:
            answer.append(-1)

    return answer