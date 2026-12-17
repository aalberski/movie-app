import { useMovieContext, type Movie } from "../context/MovieContext";
import { Button } from "./Button";

export function MovieList() {
    const {movies, resetData} = useMovieContext()

    if(movies.length === 0){
        return <p className="text-center text-zinc-500 py-12">No movies yet. Import your data to get started.</p>
    }

    return <div className="flex flex-col gap-3">
        <div className="bg-zinc-800 rounded-2xl w-full">
            {movies.map(movie => (
                <MovieItem key={movie.id} movie={movie}/>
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

    return <div>{movie.id}</div>
}