import streamlit as st
import pandas as pd
from recommender import load_data, recommend

st.set_page_config(page_title="Movie Recommendation System", page_icon="🎬")
st.title("🎬 Movie Recommendation System")
st.write("Find movies with similar genres, stories and themes using content-based filtering.")

movies = load_data()
selected = st.selectbox("Choose a movie you like", movies["title"].tolist())
count = st.slider("Number of recommendations", 3, 8, 5)

if st.button("Recommend movies", type="primary"):
    results = recommend(selected, count)
    st.subheader("Recommended for you")
    for _, row in results.iterrows():
        with st.container(border=True):
            st.markdown(f"**{row['title']}**")
            st.caption(row["genres"])
            st.write(row["description"])
            st.write(f"Cast: {row['cast']}")
            st.caption(f"Content similarity: {row['similarity']:.0%}")

st.divider()
st.caption("Educational demo: recommendations are based on a small sample catalogue, not personal viewing history.")
