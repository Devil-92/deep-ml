def distance(a, b):
    import numpy as np 
    ans = 0 
    for i in range(len(a)) :
            ans += abs(a[i] - b[i]) ** 2
    return np.sqrt(ans)

