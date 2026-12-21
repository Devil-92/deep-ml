def match(taste, movie):
    ans = 0 
    for i in range(len(taste)) :
        ans += (taste[i] * movie[i])
    return ans
