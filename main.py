import numpy as np
import pandas as pd
from flask import Flask, render_template, request, jsonify, redirect, url_for
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pickle

# Load the NLP model and vectorizer
clf = pickle.load(open('nlp_model.pkl', 'rb'))
vectorizer = pickle.load(open('tranform.pkl', 'rb'))

# Global variables for similarity data
data = None
similarity = None

def load_similarity_data():
    """Load movie data and create similarity matrix"""
    global data, similarity
    if data is None:
        data = pd.read_csv('main_data.csv')
        cv = CountVectorizer()
        count_matrix = cv.fit_transform(data['comb'])
        similarity = cosine_similarity(count_matrix)

def get_movie_recommendations(movie_title):
    """Get movie recommendations based on title"""
    load_similarity_data()

    movie_title = movie_title.lower().strip()

    # Check if movie exists in database
    if movie_title not in data['movie_title'].str.lower().values:
        return None

    # Find the movie index
    movie_idx = data[data['movie_title'].str.lower() == movie_title].index[0]

    # Get similarity scores and sort
    similar_movies = list(enumerate(similarity[movie_idx]))
    similar_movies = sorted(similar_movies, key=lambda x: x[1], reverse=True)
    similar_movies = similar_movies[1:11]  # Exclude the movie itself, get top 10

    # Get recommended movie titles
    recommendations = []
    for idx, score in similar_movies:
        recommendations.append(data['movie_title'][idx])

    return recommendations

def get_movie_details(movie_title):
    """Get movie details from dataset"""
    load_similarity_data()

    movie_title = movie_title.lower().strip()
    movie_data = data[data['movie_title'].str.lower() == movie_title]

    if movie_data.empty:
        return None

    movie = movie_data.iloc[0]

    # Create a simple movie details dictionary
    details = {
        'title': movie['movie_title'].title(),
        'overview': 'A great movie featuring talented actors and directors.',
        'genres': movie.get('genres', 'Various genres'),
        'director': movie.get('director_name', 'Unknown director'),
        'cast': f"{movie.get('actor_1_name', '')}, {movie.get('actor_2_name', '')}, {movie.get('actor_3_name', '')}".strip(', '),
        'rating': 'N/A',
        'year': 'N/A',
        'recommendations': get_movie_recommendations(movie_title) or []
    }

    return details

app = Flask(__name__)

@app.route("/")
@app.route("/home")
def home():
    """Home page with movie search"""
    load_similarity_data()
    suggestions = get_suggestions()
    error = request.args.get('error')
    searched_movie = request.args.get('searched_movie')
    return render_template('home.html',
                         suggestions=suggestions,
                         error=error,
                         searched_movie=searched_movie)

@app.route("/search", methods=["GET", "POST"])
def search_movie():
    """Search for a movie and show recommendations"""
    if request.method == "POST":
        movie_title = request.form.get('movie', '').strip()

        if not movie_title:
            return render_template('home.html',
                                 suggestions=get_suggestions(),
                                 error="Please enter a movie name")

        recommendations = get_movie_recommendations(movie_title)

        if recommendations is None:
            return render_template('home.html',
                                 suggestions=get_suggestions(),
                                 error="Movie not found in our database. Please check the spelling or try another movie.",
                                 searched_movie=movie_title)

        return render_template('results.html',
                             searched_movie=movie_title,
                             recommendations=recommendations[:6])

    # GET request - redirect to home
    return redirect(url_for('home'))

def get_suggestions():
    """Get movie suggestions for autocomplete"""
    load_similarity_data()
    return list(data['movie_title'].str.title().unique()[:50])

@app.route("/movie/<movie_title>")
def movie_details(movie_title):
    """Show detailed movie information"""
    details = get_movie_details(movie_title)

    if details is None:
        return render_template('error.html', message="Movie not found")

    return render_template('movie_details.html', movie=details)

if __name__ == '__main__':
    app.run(debug=True)
