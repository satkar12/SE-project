from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd

app = Flask(__name__)
CORS(app)

# ------- HOME ROUTE -------
@app.route("/")
def home():
    return "Backend Running 👍"


# ------- LOAD MODEL & DATA -------
knn = joblib.load("knn_model.pkl")
csr_data = joblib.load("csr_data.pkl")
final_dataset = pd.read_csv("final_dataset.csv")
movies = pd.read_csv("movies.csv")

# ------- RECOMMEND ROUTE -------
@app.route("/recommend", methods=["POST"])
def recommend():
    movie_name = request.json["movie"]

    movie_list = movies[movies['title'].str.contains(movie_name, case=False, regex=False)]

    if len(movie_list) == 0:
        return jsonify({"error": "Movie not found"})

    movie_idx = movie_list.iloc[0]['movieId']
    movie_idx = final_dataset[final_dataset['movieId'] == movie_idx].index[0]

    distances, indices = knn.kneighbors(csr_data[movie_idx], n_neighbors=11)

    recommendations = []
    for i in range(1, len(distances[0])):
        movie_id = final_dataset.iloc[indices[0][i]]["movieId"]
        title = movies[movies["movieId"] == movie_id]["title"].values[0]
        recommendations.append(title)

    return jsonify({"recommendations": recommendations})
if __name__ == "__main__":
    app.run(debug=True)
