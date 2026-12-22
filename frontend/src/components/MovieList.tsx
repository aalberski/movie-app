import { useMovieContext, type Movie } from "../context/MovieContext";
import { Button } from "./Button";
import { Poster } from "./Poster";

export function MovieList() {
    const {movies, resetData} = useMovieContext()

    if(movies.length === 0){
        return <p className="text-center text-zinc-500 py-12">No movies yet. Import your data to get started.</p>
    }

    return <div className="flex flex-col gap-3">
        <div className="grid grid-cols-8 bg-zinc-800 rounded-2xl w-full">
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
    // const {} = useMovieContext()

    return <div className="p-4">
        <Poster posterPath={movie.poster_path} title={movie.title}/>
        <span>{movie.title}</span>
    </div>
        
}