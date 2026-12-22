import type { ComponentProps } from "react"
import { useMovieContext } from "../context/MovieContext"

export default function Stats(){
    const {movies} = useMovieContext()

    const genreCounts: Record<string, number> = {}

    let total_runtime = 0
    let average_rating = 0

    for( const m of movies){
        total_runtime += m.runtime ?? 0
        average_rating += m.user_rating ?? 0

        for(const g of m.genres ?? []) {
            genreCounts[g.name] = (genreCounts[g.name] ?? 0 ) + 1
        }
    }

    let top_genre = "-"
    let top_count = 0

    for(const [name, count] of Object.entries(
        genreCounts)) {
            if(count > top_count){
                top_genre = name
                top_count = count
            }
        }

    total_runtime = Math.round((total_runtime/60 + Number.EPSILON) * 100) / 100
    average_rating = Math.round((average_rating/movies.length + Number.EPSILON) * 100) / 100

    return <div className="flex flex-col gap-4">
        <h1 className="text-5xl">Your Stats</h1>
        <div className="flex gap-4">
            <Stat statistic={movies.length}>movies watched</Stat>
            <Stat statistic={total_runtime}>hours of runtime</Stat>
            <Stat statistic={average_rating}>your average rating</Stat>
            <Stat statistic={top_genre}>your top genre</Stat>
        </div>
    </div>
}

type StatProps = {
    statistic: any
} & ComponentProps<"div">

function Stat({statistic, children, ...props}: StatProps) {
    return <div
    {...props}
    className="w-full flex flex-col bg-zinc-800 p-4 rounded-2xl"
    >
        <span className="text-amber-300 text-4xl">{statistic}</span>
        <span className="text-zinc-400">{children}</span>
    </div>
}