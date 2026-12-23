import { useEffect, useState } from "react";
import { useMovieContext, type Recommendation } from "../context/MovieContext";
import { Poster } from "../components/Poster";



export default function Recommendations(){
    const {movies, getAllRecommendations} = useMovieContext()
    const [recs, setRecs] = useState<Recommendation[]>([])
    const [minRating, setMinRating] = useState<number>(0)

    useEffect(() => {
        if (movies.length === 0) return
        let cancelled = false
        getAllRecommendations(minRating).then(r => {
            if (!cancelled) setRecs(r)
        })
        return () => { cancelled = true }
    }, [movies, minRating])

    

    if(movies.length === 0){
        return <p className="text-center text-zinc-500 py-12">No movies yet. Import your data to get started.</p>
    }

    return <div>
        <span>Min rating: </span>
        <input type="range" min={0} max={10} step={0.5} value={minRating} onChange={(e) => setMinRating(Number(e.target.value)) }/>
        <span>{minRating}</span>
        <div className="grid grid-cols-[repeat(auto-fill,minmax(140px,1fr))] gap-4 p-4 bg-zinc-800 rounded-2xl w-full">
            {recs.map(rec => (
                <div className="flex flex-col gap-2 min-w-0">
                    <Poster id={rec.id} title={rec.title} posterPath={rec.poster_path}></Poster>
                    <span className="text-sm truncate">{rec.title}</span>
                </div>
            ))}
        </div>
    </div>

    
}