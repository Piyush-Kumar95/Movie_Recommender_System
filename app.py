import streamlit as st

import pickle
import pandas as pd

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distance = similarity[movie_index]
    movie_list = sorted(list(enumerate(distance)),reverse=True,key=lambda x:x[1])[1:6]
    
    recommend_movie = []
    for i in movie_list:
       recommend_movie.append(movies.iloc[i[0]].title)
    return recommend_movie                   



Movie_dict = pickle.load(open('movie.pkl','rb'))
movies = pd.DataFrame(Movie_dict)

similarity = pickle.load(open('similarity.pkl','rb'))

st.title("Movie Recommender System")

select_movie = st.selectbox(
 "Select The Movie Name",
 movies['title'].values
)
st.write("You selected:", select_movie)

if st.button("Recommed"):
    
    Recommendation = recommend(select_movie)
    for i in Recommendation:
        st.write(i)