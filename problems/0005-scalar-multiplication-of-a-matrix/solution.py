def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    a = [0] * len(matrix[0])
    ans = []
    for i in range(len(matrix)) :
        ans.append(a)
    ans = [[matrix[i][j] * scalar for j in range(len(matrix[0]))] for i in range(len(matrix))]
    return ans
