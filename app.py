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
import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel

# Assuming you have a 'movies.csv' file with 'title' and 'genres' columns.
# Replace this with your actual data loading and preprocessing.
@st.cache_data
def load_data():
    df = pd.DataFrame({
        'title': ['Inception', 'The Matrix', 'Interstellar', 'The Dark Knight', 'Pulp Fiction', 'Forrest Gump', 'The Shawshank Redemption'],
        'genres': ['Sci-Fi', 'Sci-Fi', 'Sci-Fi', 'Action', 'Crime', 'Drama', 'Drama']
    })
    return df

movies_df = load_data()

# Create a TF-IDF vectorizer and compute the cosine similarity matrix
tfidf_vectorizer = TfidfVectorizer(stop_words='english')
tfidf_matrix = tfidf_vectorizer.fit_transform(movies_df['genres'])
similarity_matrix = linear_kernel(tfidf_matrix, tfidf_matrix)

def recommend_movies(movie_title, similarity_matrix):
    """
    Recommends movies based on the similarity matrix.
    """
    # Get the index of the movie that matches the title
    movie_index = movies_df[movies_df['title'] == movie_title].index[0]

    # Get the similarity scores for that movie
    similarity_scores = list(enumerate(similarity_matrix[movie_index]))

    # Sort the movies based on the similarity scores
    similarity_scores = sorted(similarity_scores, key=lambda x: x[1], reverse=True)

    # Get the scores of the 5 most similar movies (excluding the movie itself)
    movie_indices = [i[0] for i in similarity_scores[1:6]]
    
    # Return the titles of the recommended movies
    return movies_df['title'].iloc[movie_indices]

# Set the title and the background image using a markdown block with unsafe_allow_html=True
st.set_page_config(page_title="Movie Recommender", layout="centered")

st.markdown(
    """
    <style>
    .stApp {
        background-image: url("https://images.unsplash.com/photo-1542204165-65bf26472b9b?q=80&w=1974&auto=format&fit=crop&ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D");
        background-size: cover;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }
    .main-header {
        color: #f0f2f6; /* Lighter color for better visibility on dark background */
        text-align: center;
        font-size: 2.5em;
        font-weight: bold;
        text-shadow: 2px 2px 4px #000000; /* Text shadow for better readability */
    }
    .stSelectbox, .stButton, .stText, .stMarkdown, .stSubheader, .stAlert, .stSpinner {
        color: #f0f2f6; /* Lighter color for text */
        text-shadow: 1px 1px 2px #000000;
    }
    .stSelectbox div[data-baseweb="select"] div {
        background-color: rgba(49, 51, 63, 0.7); /* Semi-transparent background for select box */
        color: #f0f2f6;
    }
    .stButton button {
        background-color: #e63946; /* A contrasting color for the button */
        color: white;
        font-weight: bold;
    }
    
    h1 {
     /* This line makes the heading text black */
     color: #000000;
    text-align: center;
    font-size: 2.5em;
    font-weight: bold;
    text-shadow: 2px 2px 4px #FFFFFF; /* A white text shadow can help it stand out on the image */
    }
    .stButton button:hover {
        background-color: #d62828; /* Slightly darker on hover */
    }
    </style>
    """,
    unsafe_allow_html=True
)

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