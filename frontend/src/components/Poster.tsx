type PosterProps = {
    id: number
    title: string
    posterPath: string | null
    // variant?: "big" | "small"
}

export function Poster({id, title, posterPath}: PosterProps) {

    return (
        <div className="w-full aspect-2/3 rounded overflow-hidden bg-zinc-700">
            <a href={`https://www.themoviedb.org/movie/${id}`}>
                <img className="w-full h-full object-cover"
                src={`https://image.tmdb.org/t/p/w342${posterPath}`}
                alt={title}
                loading="lazy" />
            </a>
        </div>
    )
}