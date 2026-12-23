import numpy as np
def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    matrix = np.array(matrix)
    if mode == 'column' :
        ans = np.sum(matrix , axis = 0)
        return ans/matrix.shape[0]
    else :
        ans = np.sum(matrix , axis = 1)
        return ans/matrix.shape[1]
