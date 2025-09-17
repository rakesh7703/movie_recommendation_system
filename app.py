import streamlit as st
import pandas as pd
import pickle

# --- Load the saved data ---
try:
    similarity_matrix = pickle.load(open('similarity_matrix.pkl', 'rb'))
    movies_df = pickle.load(open('movies_df.pkl', 'rb'))
except FileNotFoundError:
    st.error("Data files not found. Please run the 'save_data.py' script first.")
    st.stop()

# --- Recommendation Function ---
def recommend_movies(movie_title, similarity_matrix, num_recommendations=5):
    if movie_title not in similarity_matrix.columns:
        return ["Movie not found. Please try another one."]

    movie_scores = similarity_matrix[movie_title]
    recommended_movies = movie_scores.sort_values(ascending=False).iloc[1:num_recommendations+1]
    return recommended_movies.index.tolist()

# --- Streamlit App Layout ---
st.title('Movie Recommender System')

movie_list = movies_df['title'].values

selected_movie = st.selectbox(
    'Select a movie you like:',
    movie_list
)

if st.button('Show Recommendations'):
    with st.spinner('Generating recommendations...'):
        recommendations = recommend_movies(selected_movie, similarity_matrix)
        
    st.subheader(f"Recommendations for '{selected_movie}':")
    for movie in recommendations:
        st.write(f"🎬 {movie}")