import os
import streamlit as st
import pandas as pd
from src.recommender import recommend, search_movies

# Base directory
BASE_DIR = os.path.dirname(os.path.dirname(__file__))

# Page Config
st.set_page_config(
    page_title="Movie Recommender",
    page_icon="🎬",
    layout="centered"
)

# Load Data
@st.cache_data
def load_data():
    file_path = os.path.join(BASE_DIR, "data", "processed", "movies_processed.csv")
    df = pd.read_csv(file_path)

    # 🔥 Fix: clean title column
    df = df.dropna(subset=['title'])
    df['title'] = df['title'].astype(str)

    return df

df = load_data()

# Sidebar
st.sidebar.subheader("🎛️ Controls")

num_recs = st.sidebar.slider(
    "Number of Recommendations",
    min_value=5,
    max_value=20,
    value=10
)

st.sidebar.markdown("---")
st.sidebar.subheader("🔥 Popular Movies")

top_movies = (
    df.groupby("title")["rating"]
    .count()
    .sort_values(ascending=False)
    .head(5)
)

for movie in top_movies.index:
    st.sidebar.write(movie)

# Dataset Stats
st.sidebar.markdown("---")
st.sidebar.subheader("📊 Dataset Stats")

st.sidebar.write(f"Users: {df['userId'].nunique():,}")
st.sidebar.write(f"Movies: {df['movieId'].nunique():,}")
st.sidebar.write(f"Ratings: {len(df):,}")

# Title
st.title("🎬 Movie Recommendation Platform")
st.markdown("### Find movies similar to your favorite ones")
st.markdown("---")

# Form
with st.form("movie_form"):

    query = st.text_input("🔍 Search Movie")

    # 🔥 Fix: generate movie list properly
    movie_list = search_movies(query, df) if query else []

    selected_movie = st.selectbox(
        "🎥 Select Movie",
        movie_list if movie_list else ["Type to search..."]
    )

    submit = st.form_submit_button("🚀 Get Recommendations")

# Results
if submit:

    if not query or selected_movie == "Type to search...":
        st.warning("⚠️ Please search and select a valid movie")

    else:
        with st.spinner("Finding similar movies..."):
            recommendations = recommend(selected_movie, n=num_recs)

        st.markdown("## 🎯 Recommended Movies")
        st.markdown("---")

        cols = st.columns(2)

        for i, movie in enumerate(recommendations):
            cols[i % 2].write(f"⭐ {movie}")

# Footer
st.markdown("---")
st.caption("MovieLens Recommendation System | Data Science Project")