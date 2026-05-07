import pandas as pd

movies = pd.read_csv("movies.csv")
ratings = pd.read_csv("ratings.csv")

movies['title'] = movies['title'].str.strip()

data = pd.merge(ratings, movies, on="movieId")

user_movie_matrix = data.pivot_table(
    index='userId',
    columns='title',
    values='rating'
).fillna(0)

# 🔥 FIXED RECOMMENDATION FUNCTION
def recommend_movies(movie_name):
    
    # STEP 1: partial match search
    matches = [col for col in user_movie_matrix.columns 
               if movie_name.lower() in col.lower()]
    
    if len(matches) == 0:
        return ["Movie not found 😢 Try full name like 'Toy Story (1995)'"]

    movie = matches[0]  # take first match

    movie_ratings = user_movie_matrix[movie]

    similar_movies = user_movie_matrix.corrwith(movie_ratings)

    corr_df = pd.DataFrame(similar_movies, columns=['Correlation'])
    corr_df.dropna(inplace=True)

    recommendations = corr_df.sort_values('Correlation', ascending=False).head(10)

    return recommendations.index.tolist()