<<<<<<< HEAD
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import pickle

# Load and process your data to get the movie_similarity_df and movies dataframe
# (Paste all your previous data loading and matrix creation code here)
ratings = pd.read_csv('ml-latest-small/ratings.csv')
movies = pd.read_csv('ml-latest-small/movies.csv')
df = pd.merge(ratings, movies, on='movieId')
user_movie_matrix = df.pivot_table(index='userId', columns='title', values='rating').fillna(0)
movie_similarity = cosine_similarity(user_movie_matrix.T)
movie_similarity_df = pd.DataFrame(movie_similarity, index=user_movie_matrix.columns, columns=user_movie_matrix.columns)

# Save the similarity matrix and the movies dataframe
pickle.dump(movie_similarity_df, open('similarity_matrix.pkl', 'wb'))
pickle.dump(movies, open('movies_df.pkl', 'wb'))

=======
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import pickle

# Load and process your data to get the movie_similarity_df and movies dataframe
# (Paste all your previous data loading and matrix creation code here)
ratings = pd.read_csv('ml-latest-small/ratings.csv')
movies = pd.read_csv('ml-latest-small/movies.csv')
df = pd.merge(ratings, movies, on='movieId')
user_movie_matrix = df.pivot_table(index='userId', columns='title', values='rating').fillna(0)
movie_similarity = cosine_similarity(user_movie_matrix.T)
movie_similarity_df = pd.DataFrame(movie_similarity, index=user_movie_matrix.columns, columns=user_movie_matrix.columns)

# Save the similarity matrix and the movies dataframe
pickle.dump(movie_similarity_df, open('similarity_matrix.pkl', 'wb'))
pickle.dump(movies, open('movies_df.pkl', 'wb'))

>>>>>>> a9006992ab78e2eb8d3dd14c591d016003450ec9
print("Data saved successfully!")