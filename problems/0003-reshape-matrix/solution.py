import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    c = len(a)
    d = len(a[0])
    n , m = new_shape
    if c * d != n * m :
        return []
    return np.array(a).reshape(new_shape).tolist()