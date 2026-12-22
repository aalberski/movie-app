import type { Movie } from "../context/MovieContext"

type PosterProps = {
    movie: Movie
    // variant?: "big" | "small"
}

export function Poster({ movie}: PosterProps) {

    return (
        <div className="w-full aspect-2/3 rounded overflow-hidden bg-zinc-700">
            <a href={`https://www.themoviedb.org/movie/${movie.tmdb_id}`}>
                <img className="w-full h-full object-cover"
                src={`https://image.tmdb.org/t/p/w342${movie.poster_path}`}
                alt={movie.title}
                loading="lazy" />
            </a>
        </div>
    )
}