type PosterProps = {
    posterPath: string
    title: string
    variant?: "big" | "small"
}

export function Poster({ posterPath, title, variant = "small" }: PosterProps) {

    return (
        <div className={`poster poster--${variant}`}>
            <img className="rounded" src={`https://image.tmdb.org/t/p/w200${posterPath}`} alt={title} />
        </div>
    )
}