# Import libraries
import streamlit as st
import pickle
import pandas as pd


# Load movie dataset
movies_list = pickle.load(open("movies.pkl", "rb"))

# Extract movie titles
movies_list_title = movies_list["title"].values

# Load similarity matrix
similarity = pickle.load(open("similarity.pkl", "rb"))


# Recommendation function
def recommend(movie):

    movie_index = movies_list[movies_list["title"] == movie].index[0]

    distances = similarity[movie_index]

    sorted_movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []

    for i in sorted_movie_list:

        movie_data = movies_list.iloc[i[0]]

        poster_path = movie_data["poster_path"]

        # Handle missing posters
        if pd.notna(poster_path) and poster_path:
            poster = "https://image.tmdb.org/t/p/w500" + poster_path
        else:
            poster = "https://placehold.co/300x450?text=No+Poster"

        # Store movie information
        recommended_movies.append({
            "title": movie_data["title"],
            "poster": poster,
            "overview": movie_data["overview"]
        })

    return recommended_movies


# Streamlit page title
st.title("🎬 Project Movie Recommender System")


# Movie selection dropdown
selected_movie_name = st.selectbox(
    "What is the movie name?",
    movies_list_title
)


# Recommend button
if st.button("Recommend"):

    st.session_state.recommendations = recommend(selected_movie_name)

    # Clear previously selected movie details
    st.session_state.selected_details = None


# Display recommended movies
if "recommendations" in st.session_state:

    st.subheader("Recommended Movies")

    col = st.columns(5)

    for i, movie in enumerate(st.session_state.recommendations):

        with col[i]:

            # Movie title
            st.write(f"**{movie['title']}**")

            # Movie poster
            st.image(movie["poster"], use_container_width=True)

            # View details button
            if st.button("View Details", key=f"details_{i}"):

                st.session_state.selected_details = movie


# Display selected movie details
if st.session_state.get("selected_details") is not None:

    movie = st.session_state.selected_details

    st.divider()

    st.header("🎥 Movie Details")

    col1, col2 = st.columns([1, 2])

    with col1:

        st.image(movie["poster"], use_container_width=True)

    with col2:

        st.subheader(movie["title"])

        st.write("### Description")

        overview = movie["overview"]

        if pd.notna(overview) and overview:
            st.write(overview)
        else:
            st.write("Description is not available for this movie.")