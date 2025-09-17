  import React, { useEffect, useState } from "react";
  import { useParams, Link } from "react-router-dom";
  import "../App.css";

  function MovieDetails() {
    const { id } = useParams();
    const [movie, setMovie] = useState(null);

    useEffect(() => {
      fetch(`http://127.0.0.1:3001/api/movies/${id}`)
        .then((res) => res.json())
        .then((data) => setMovie(data))
        .catch((err) => console.error("Error fetching movie:", err));
    }, [id]);

    if (!movie) return <p>Loading...</p>;

    return (
      <div className="movie-details">
        <h2>{movie.title}</h2>
        <p><strong>Tagline:</strong> {movie.tagline}</p>
        <p><strong>Overview:</strong> {movie.overview}</p>
        <p><strong>Release Date:</strong> {new Date(movie.release_date).toLocaleDateString()}</p>
        <p><strong>Runtime:</strong> {movie.runtime}</p>
        <p><strong>Vote Average:</strong> ⭐ {movie.vote_average}/10</p>
        <p><strong>Status:</strong> {movie.status}</p>
        <p><strong>Budget:</strong> ${movie.budget}</p>
        <p><strong>Revenue:</strong> ${movie.revenue}</p>

        <br />
        <Link to="/">⬅ Back to Movies</Link>
      </div>
    );
  }

  export default MovieDetails;
