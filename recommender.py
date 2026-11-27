from pathlib import Path
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DATA_FILE = Path(__file__).with_name("movies.csv")

def load_data():
    return pd.read_csv(DATA_FILE).fillna("")

def build_similarity(data):
    # Combine movie metadata into one text profile.
    profile = (
        data["genres"].astype(str) + " " +
        data["description"].astype(str) + " " +
        data["cast"].astype(str)
    )
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform(profile)
    return cosine_similarity(matrix)

def recommend(title, count=5):
    data = load_data()
    matches = data.index[data["title"] == title].tolist()
    if not matches:
        raise ValueError(f"Movie not found: {title}")
    similarity = build_similarity(data)
    movie_index = matches[0]
    scores = list(enumerate(similarity[movie_index]))
    scores = sorted(scores, key=lambda item: item[1], reverse=True)
    results = []
    for index, score in scores:
        if index != movie_index:
            results.append({
                "title": data.iloc[index]["title"],
                "genres": data.iloc[index]["genres"],
                "description": data.iloc[index]["description"],
                "cast": data.iloc[index]["cast"],
                "similarity": float(score)
            })
        if len(results) == count:
            break
    return pd.DataFrame(results)
