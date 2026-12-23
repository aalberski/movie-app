import { useMovieContext, type Movie } from "../context/MovieContext";
import { Button } from "./Button";
import { Poster } from "./Poster";

export function MovieList() {
    const {movies, resetData} = useMovieContext()

    if(movies.length === 0){
        return <p className="text-center text-zinc-500 py-12">No movies yet. Import your data to get started.</p>
    }

    return <div className="flex flex-col gap-3">
        <div className="grid grid-cols-[repeat(auto-fill,minmax(140px,1fr))] gap-4 p-4 bg-zinc-800 rounded-2xl w-full">
            {movies.map(movie => (
                <MovieItem key={movie.tmdb_id} movie={movie}/>
            ))}
        </div>
        <Button onClick={resetData} variant="ghost-destructive">Reset data</Button>
    </div>
}

type MovieItemProps = {
    movie: Movie
}

function MovieItem({movie}: MovieItemProps) {

    return <div className="flex flex-col gap-2 min-w-0">
        <Poster id={movie.tmdb_id} title={movie.title} posterPath={movie.poster_path}/>
        <span className="text-sm truncate">{movie.title}</span>
    </div>
        
}