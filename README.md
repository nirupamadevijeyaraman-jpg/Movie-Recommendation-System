# Movie Recommendation System

A beginner-friendly content-based movie recommendation project using Python, TF-IDF and cosine similarity, with a Streamlit interface.

## Features
- Select a movie from the sample catalogue
- Recommends similar movies based on genre, description and cast
- Uses TF-IDF text vectorization
- Uses cosine similarity to rank recommendations
- Adjustable number of recommendations
- Displays short descriptions and similarity scores

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Project files
- `app.py` — Streamlit user interface
- `recommender.py` — text processing and recommendation logic
- `movies.csv` — sample movie catalogue
- `requirements.txt` — dependencies

## How it works
1. Read movie details from the CSV file.
2. Combine each movie's genre, description and cast into a text profile.
3. Convert profiles into TF-IDF vectors.
4. Calculate cosine similarity between movie profiles.
5. Rank movies by similarity and display the closest matches.

## Limitation
This is a small educational sample catalogue. Recommendations are based on metadata similarity and do not learn from user ratings or viewing history. Add a larger, properly licensed movie dataset to build a more useful recommender.
