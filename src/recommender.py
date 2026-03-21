import pickle
import numpy as np
import os

# Base directory
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "models")


movie_similarity = None
title_to_id = None
id_to_title = None


def load_models():
    global movie_similarity, title_to_id, id_to_title

    if movie_similarity is None:
        with open(os.path.join(MODEL_PATH, "movie_similarity.pkl"), "rb") as f:
            movie_similarity = pickle.load(f)

    if title_to_id is None:
        with open(os.path.join(MODEL_PATH, "title_to_id.pkl"), "rb") as f:
            title_to_id = pickle.load(f)

    if id_to_title is None:
        with open(os.path.join(MODEL_PATH, "id_to_title.pkl"), "rb") as f:
            id_to_title = pickle.load(f)


def recommend(movie_name, n=10):
    """
    Recommend top N similar movies
    """

    load_models()

    if movie_name not in title_to_id:
        return ["Movie not found. Please try another name."]

    movie_idx = title_to_id[movie_name]
    similarity_scores = movie_similarity[movie_idx]

    similar_indices = np.argsort(similarity_scores)[::-1][1:n+1]
    recommendations = [id_to_title[i] for i in similar_indices]

    return recommendations


def search_movies(query, df=None):
    if not query:
        return []

    query = query.lower()

    if df is not None:
        return (
            df[df['title'].str.lower().str.contains(query)]['title']
            .drop_duplicates()
            .head(10)
            .tolist()
        )

    return []