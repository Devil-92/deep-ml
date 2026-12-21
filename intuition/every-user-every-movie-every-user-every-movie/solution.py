def all_scores(movies, tastes):
    import numpy as np 
    movies = np.array(movies)
    tastes = np.array(tastes)
    return (movies @ tastes)
