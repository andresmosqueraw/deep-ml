import numpy as np

def scores(movies, taste):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # taste: how much you like each genre (a numpy array), the same genres in the same order
    # return how much you'll enjoy each movie: one score per movie
    size_vector_taste = np.sum(np.sqrt(taste))
    size_vectors_movies = np.sum(np.sqrt(movies), axis=1)
    product_vectors = size_vector_taste * size_vectors_movies
    dot_movies_taste = np.dot(movies, taste)
    score = dot_movies_taste / product_vectors
    return dot_movies_taste