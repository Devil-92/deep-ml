def inverse_2x2(matrix: list[list[float]]) -> list[list[float]] | None:
    m , n = matrix
    a , b = m 
    c , d = n 
    if a * d == c * b :
        return None
    ans = [[0 , 0] , [0 , 0]]
    det = a*d - c*b
    ans[0][0] = d / det
    ans[0][1] = - 1 * b /det
    ans[1][0] = -1 * c /det
    ans[1][1] = a/det
    return ans