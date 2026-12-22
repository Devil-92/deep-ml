def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    if len(a[0]) != len(b) :
        return -1
    ans = []
    for i in range(len(a)) :
        temp = []
        for j in range(len(b[0])) :
            t = 0 
            for k in range(len(a[0])) :
                t += (a[i][k] * b[k][j])
            temp.append(t)
        ans.append(temp)
    # for i in range(len(ans)) :
    #     for j in range(i + 1 , len(ans)) :
    #         ans[i][j] , ans[j][i] = ans[j][i] , ans[i][j]
    return ans