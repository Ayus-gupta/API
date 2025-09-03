from flask import Flask, render_template, request
from Get_trend import TMBD

app = Flask(__name__)

@app.route("/",methods=["GET", "POST"])
def index():
    if request.method == "POST":
        genre = request.form["genre"]
        movies = TMBD(genre)
        return render_template("show.html", genre=genre, movies=movies)
    return render_template("index.html")


@app.route("/Privacy-Policy")
def privacy_policy():
    return render_template("Privacy-Policy.html")

if __name__ == "__main__":
    app.run(debug=True)
