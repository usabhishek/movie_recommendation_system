import pickle
import numpy as np
import os

# Base directory
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "models")

# Load models (once at import time)
with open(os.path.join(MODEL_PATH, "movie_similarity.pkl"), "rb") as f:
    movie_similarity = pickle.load(f)

with open(os.path.join(MODEL_PATH, "title_to_id.pkl"), "rb") as f:
    title_to_id = pickle.load(f)

with open(os.path.join(MODEL_PATH, "id_to_title.pkl"), "rb") as f:
    id_to_title = pickle.load(f)


# 🎯 Recommendation Function
def recommend(movie_name, n=10):
    """
    Recommend top N similar movies
    """

    if movie_name not in title_to_id:
        return ["Movie not found. Please try another name."]

    movie_idx = title_to_id[movie_name]
    similarity_scores = movie_similarity[movie_idx]

    # Get top similar movies
    similar_indices = np.argsort(similarity_scores)[::-1][1:n+1]
    recommendations = [id_to_title[i] for i in similar_indices]

    return recommendations


# 🔍 Search Function
def search_movies(query):
    """
    Return matching movie names (for UI search)
    """
    query = query.lower()

    results = [
        title for title in title_to_id.keys()
        if query in title.lower()
    ]

    return results[:10]