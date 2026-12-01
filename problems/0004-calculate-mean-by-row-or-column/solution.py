def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    means = [sum(r) / len(r) for r in matrix] if mode == 'row' else [sum(c) / len(c) for c in zip(*matrix)]
    return means