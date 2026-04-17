from flask import Flask, render_template, request
from recommend import recommend

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    movies = []

    if request.method == 'POST':
        movie_name = request.form['movie']
        movies = recommend(movie_name)

    return render_template('index.html', movies=movies)

if __name__ == '__main__':
    app.run(debug=True)