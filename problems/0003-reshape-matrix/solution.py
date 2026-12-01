import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    n = sum(len(l) for l in a)
    r, c = new_shape
    a = np.array(a)
    reshaped_matrix = a.reshape(r, c).tolist() if r * c == n else []
    return reshaped_matrix