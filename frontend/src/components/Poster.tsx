import { useEffect, useState } from "react"

type PosterProps = {
    movieID: number
    variant?: "big" | "small"
}

export function Poster({ movieID, variant = "small" }: PosterProps) {
    const [path, setPath] = useState<string | null>(null)

    useEffect(() => {
        let ignore = false
        setPath(null)

        fetch(`/api/data/poster/${movieID}`)
            .then(res => (res.ok ? res.json() : null))
            .then(data => {
                if (!ignore) setPath(data?.poster_path ?? null)
            })
            .catch(console.error)

        return () => { ignore = true }
    }, [movieID])

    return (
        <div className={`poster poster--${variant}`}>
            {path && <img src={`https://image.tmdb.org/t/p/w200${path}`} alt="Movie poster" />}
        </div>
    )
}