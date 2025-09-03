import requests

API_KEY = "f2230ddfaeff18bd0272388e387ddcf3"   # Replace with your TMDb key
BASE_URL = "https://api.themoviedb.org/3"

def TMBD(genre_name):
    """
    Fetch top 10 trending movies by genre from TMDb API
    """

    # Step 1: Get all genres (ID ↔ Name mapping)
    genre_url = f"{BASE_URL}/genre/movie/list?api_key={API_KEY}&language=en-US"
    response = requests.get(genre_url).json()
    genres = {g["name"].lower(): g["id"] for g in response["genres"]}

    if genre_name.lower() not in genres:
        return []

    genre_id = genres[genre_name.lower()]

    # Step 2: Fetch movies with that genre
    discover_url = (
        f"{BASE_URL}/discover/movie?api_key={API_KEY}"
        f"&with_genres={genre_id}&sort_by=popularity.desc"
    )
    movies = requests.get(discover_url).json().get("results", [])

    return movies[:10]  # return top 10
