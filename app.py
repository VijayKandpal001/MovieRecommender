import streamlit as st
import pandas as pd
import pickle
import requests
import os
from dotenv import load_dotenv
load_dotenv()
api_key=os.getenv("TMDB_API_KEY")
def get_posters(movie_id): 
    req= requests.get("https://api.themoviedb.org/3/movie/{}?api_key={}".format(movie_id,api_key))
    return     f"https://image.tmdb.org/t/p/w500{req.json()['poster_path']}"

def recommended_movies(movie):
    movie_index=movies_df[movies_df['title']==movie].index[0]
    distance=vectorsSim[movie_index]
    final_movies_name=[]
    final_movies_posters=[]
    recommendation=sorted(list(enumerate(distance)), reverse=True, key=lambda x:x[1])[1:6]
    for i in recommendation:
        final_movies_name.append(movies_df.iloc[i[0]].title)
        final_movies_posters.append(get_posters(movies_df.iloc[i[0]].id))
    return final_movies_name,final_movies_posters

vectorsSim=pickle.load(open("vectorsSim.pkl","rb"))
st.title("Movie Recommender System")

movies_df=pd.DataFrame(pickle.load(open("movies.pkl", "rb")))
user_input = st.selectbox(
    "Enter the movie to get recommendation:",
    movies_df['title'].values,
    index=None,
    placeholder="Enter the movie name here...",
)

if st.button("Recommend", type="primary"):
    movie_names, movie_posters=recommended_movies(user_input)

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.image(movie_posters[0],caption=movie_names[0])
    with col2:
        st.image(movie_posters[1],caption=movie_names[1])
    with col3:
        st.image(movie_posters[2],caption=movie_names[2])
    with col4:
        st.image(movie_posters[3],caption=movie_names[3])
    with col5:
        st.image(movie_posters[4],caption=movie_names[4])
    st.markdown("<br>", unsafe_allow_html=True)
st.markdown("""
    <style>
    .stButton>button {
        background-color: #FF4B4B;
        color: white;
        font-size: 18px;
        padding: 10px;
    }
    .stSelectbox>div>input {
        font-size: 18px;
        padding: 10px;
    }
    </style>
    """, unsafe_allow_html=True)
