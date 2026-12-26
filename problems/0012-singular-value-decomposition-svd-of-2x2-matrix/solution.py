import numpy as np

def svd_2x2_singular_values(A: np.ndarray) -> tuple:
    eigenval , u = np.linalg.eigh(A@A.T)
    _ , v = np.linalg.eigh(A.T@A)
    if eigenval[1] >= eigenval[0] :
        eigenval[0] , eigenval[1] = eigenval[1] , eigenval[0]
        u = u[ : , [1, 0]]
        v = v[ : , [1, 0]]    

    eigenval = np.sqrt(eigenval)
    eigenval = np.asarray(eigenval , float)
    return (u , eigenval , v.T)