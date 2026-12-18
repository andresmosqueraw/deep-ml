import numpy as np

def trim_to_context(input_ids, context_len: int, max_new_tokens: int) -> list:
    """
    Trim input_ids from the left so that seq_len + max_new_tokens <= context_len.

    Args:
        input_ids: 2D array-like of token IDs, shape (batch_size, seq_len).
        context_len: model's maximum context length.
        max_new_tokens: number of tokens that will be generated.

    Returns:
        A nested Python list representing the trimmed token IDs.
    """
    if max_new_tokens < 0 or context_len <= 0:
        raise ValueError("impossible")

    r = len(input_ids)
    c = len(input_ids[0])
    final_tokens = context_len - max_new_tokens

    if final_tokens <= 0:
        return [[] for _ in range(r)]

    result = []
    for i in range(r):
        result.append(input_ids[i][-final_tokens:])
    
    return result
