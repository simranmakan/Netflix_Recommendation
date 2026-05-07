import streamlit as st
from recommender import recommend_movies

st.set_page_config(page_title="Netflix Recommender", layout="wide")

# UI Styling
st.markdown("""
    <style>
    body {
        background-color: #141414;
        color: white;
    }
    .title {
        text-align: center;
        font-size: 40px;
        color: #E50914;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("<div class='title'>🎬 Netflix Movie Recommender</div>", unsafe_allow_html=True)

st.write("Enter a movie you like and get recommendations 🔥")

movie_name = st.text_input("Movie Name (try: Toy Story, Matrix, etc.)")

if st.button("Recommend"):
    results = recommend_movies(movie_name)

    st.subheader("🍿 Recommended Movies:")

    for movie in results:
        st.write("👉", movie)