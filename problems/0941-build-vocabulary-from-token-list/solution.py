def build_vocab(tokens):
    """
    Build a vocabulary dictionary from a list of tokens.

    Args:
        tokens: list of string tokens

    Returns:
        Dict mapping each unique token (sorted) to a unique integer ID starting from 0.
    """
    res = {}
    tokens_ordered = list(set(tokens))
    tokens_ordered.sort()
    for i, t in enumerate(tokens_ordered):
        res[t] = i
    return res
