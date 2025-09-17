from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import json
import os

app = FastAPI(
    title="Movies API",
    description="Simple API to fetch movie list and details",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for development, allow all origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

movies_file = os.path.join(os.path.dirname(__file__), "movies_metadata.json")
with open(movies_file, encoding="utf-8") as f:
    movies = json.load(f)


@app.get("/api/movies")
def list_movies():
    """
    Return list of movies (id, title, tagline, vote_average).
    """
    return [
        {
            "id": movie.get("id"),
            "title": movie.get("title"),
            "tagline": movie.get("tagline"),
            "vote_average": movie.get("vote_average"),
        }
        for movie in movies
    ]


@app.get("/api/movies/{movie_id}")
def get_movie(movie_id: str):
    """
    Return details of a single movie by ID.
    """
    for movie in movies:
        if str(movie.get("id")) == movie_id:
            # Format runtime and release_date
            runtime = movie.get("runtime")
            if runtime and isinstance(runtime, (int, float)):
                movie["runtime"] = f"{runtime} minutes"

            release_date = movie.get("release_date")
            if release_date:
                movie["release_date_localized"] = release_date  # frontend can localize

            return movie
    raise HTTPException(status_code=404, detail="Movie not found")
