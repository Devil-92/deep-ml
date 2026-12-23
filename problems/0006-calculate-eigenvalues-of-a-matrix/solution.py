def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    tr = matrix[0][0] + matrix[1][1]
    det = (matrix[0][0] * matrix[1][1]) - (matrix[0][1] * matrix[1][0])
    dett = ((tr)**2 - 4 * 1 * det)**0.5
    lambda1 = (tr - dett) / 2 * 1
    lambda2 = (tr + dett) / 2 * 1
    if lambda2 > lambda1 :
        return lambda2 , lambda1
    return lambda1 , lambda2
