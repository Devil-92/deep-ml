def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    m , n = len(a) , len(a[0])
    a_t = [[a[j][i] for j in range(m)] for i in range(n)]
    return a_t