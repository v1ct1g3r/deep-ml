def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    return [sum(x * y for x, y in zip(line, b)) for line in a] if len(a[0]) == len(b) else -1