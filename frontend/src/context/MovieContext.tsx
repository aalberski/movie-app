import { createContext, useContext, useEffect, useState, type ReactNode } from "react";

export type Movie = {
    tmdb_id: number
    title: string
    release_date: string | null
    user_rating: number |  null
    vote_average: number | null
    runtime: number | null
    poster_path: string
}

type Context = {
    movies: Movie[]
    refreshMovies: () => Promise<void>
    resetData: () => void
}

type MovieProviderProps = {
    children: ReactNode
}

export const MovieContext = createContext<null | Context>(null)

export function MovieProvider({children}: MovieProviderProps){
    const [movies, setMovies] = useState<Movie[]>([])

    async function refreshMovies() {
        try {
                const response = await fetch("/api/data/movies")
                if(!response.ok) throw new Error(`HTTP Error! status: ${response.status}`)
                setMovies(await response.json())
            } catch (err) {
                console.error(err)
            }
    }

    useEffect(() => {
        refreshMovies()
    }, [])

    async function resetData() {
    try {
        const response = await fetch("/api/data/reset", {method: "DELETE"});
        if(!response.ok) throw new Error(`HTTP Error! status: ${response.status}`)
        setMovies([])
    } catch(err){
        console.error(err)
    }
}

    return <MovieContext value={{movies, refreshMovies, resetData}}>{children}</MovieContext>
}

export function useMovieContext(){
    const movieContext = useContext(MovieContext)
    if(movieContext === null) throw new Error("Null context")
    return movieContext
}