import { createContext, useContext, useState, type ReactNode } from "react";

export type Movie = { id: string }

type Context = {
    movies: Movie[]
    resetData: () => void
}

type MovieProviderProps = {
    children: ReactNode
}

export const MovieContext = createContext<null | Context>(null)

export function MovieProvider({children}: MovieProviderProps){
    const [movies, setMovies] = useState<Movie[]>([])

    async function resetData() {
    try {
        const response = await fetch("/api/data/reset", {method: "DELETE"});
        if(!response.ok) throw new Error(`HTTP Error! status: ${response.status}`)
        setMovies([])
    } catch(err){
        console.error(err)
    }
}

    return <MovieContext value={{movies, resetData}}>{children}</MovieContext>
}

export function useMovieContext(){
    const movieContext = useContext(MovieContext)
    if(movieContext === null) throw new Error("Null context")
    return movieContext
}