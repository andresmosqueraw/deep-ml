def label_encode_ordinal(values: list, order: list) -> list:
    """
    Encode ordinal categorical values to integers based on specified order.
    
    Args:
        values: List of categorical values to encode
        order: List specifying the order of categories from lowest (0) to highest
    
    Returns:
        List of integers representing the encoded values
    """
    order_dict = {v: i for i, v in enumerate(order)}

    result = []
    for v in values:
        if v in order:
            result.append(order_dict[v])
        else:
            result.append(-1)
    return result