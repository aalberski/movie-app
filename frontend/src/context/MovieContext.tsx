import { createContext, useContext, useState, type ReactNode } from "react";

export type Movie = { id: string }

type Context = {
    movies: Movie[]
}

type MovieProviderProps = {
    children: ReactNode
}

export const MovieContext = createContext<null | Context>(null)

export function MovieProvider({children}: MovieProviderProps){
    const [movies, setMovies] = useState<Movie[]>([])

    return <MovieContext value={{movies}}>{children}</MovieContext>
}

export function useMovieContext(){
    const movieContext = useContext(MovieContext)
    if(movieContext === null) return Error("Null context")
    return movieContext
}