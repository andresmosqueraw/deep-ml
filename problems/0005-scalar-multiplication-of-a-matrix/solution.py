def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    # Your code here
    for row in matrix:
        for i, v in enumerate(row):
            row[i] *= scalar
    return matrix