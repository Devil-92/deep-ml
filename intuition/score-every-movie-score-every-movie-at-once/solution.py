def scores(movies, taste):
    ans = []
    for i in range(len(movies)) :
        t = 0
        for j in range(len(movies[0])) :
            t += (movies[i][j] * taste[j])
        ans.append(t)
    return ans 

