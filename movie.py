import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

movies = ['Avengers', 'Iron Man', 'Thor', 'Batman', 'Superman']
features = [
    [1, 0, 1],  # Avengers
    [1, 0, 0],  # Iron Man
    [1, 0, 1],  # Thor
    [1, 0, 0],  # Batman
    [1, 0, 1]   # Superman
]

df = pd.DataFrame(features, columns=['Action', 'Comedy', 'Fantasy'])
df['Movie'] = movies

similarity = cosine_similarity(df[['Action', 'Comedy', 'Fantasy']])

def recommend(movie_name):
    index = df[df['Movie'] == movie_name].index[0]
    distances = list(enumerate(similarity[index]))
    sorted_movies = sorted(distances, key=lambda x: x[1], reverse=True)

    print("Recommended Movies:")
    for i in sorted_movies[1:4]:
        print(df.iloc[i[0]]['Movie'])

recommend('Avengers')
