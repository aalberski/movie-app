import { createContext, useContext, useEffect, useState, type ReactNode } from "react";

export type Genre = { id: number; name: string }

export type Collection = {
    id: number
    name: string
    poster_path: string | null
    backdrop_path: string | null
}

export type ProductionCompany = {
    id: number
    name: string
    logo_path: string | null
    origin_country: string
}

export type ProductionCountry = { iso_3166_1: string; name: string }

export type SpokenLanguage = { english_name: string; iso_639_1: string; name: string }

export type Movie = {
    tmdb_id: number
    imdb_id: string | null
    title: string
    user_rating: number | null
    original_title: string | null
    original_language: string | null
    overview: string | null
    tagline: string | null
    status: string | null
    release_date: string | null
    runtime: number | null
    budget: number | null
    revenue: number | null
    popularity: number | null
    vote_average: number | null
    vote_count: number | null
    adult: boolean
    softcore: boolean
    video: boolean
    homepage: string | null
    poster_path: string | null
    backdrop_path: string | null
    belongs_to_collection: Collection | null
    genres: Genre[] | null
    origin_country: string[] | null
    production_companies: ProductionCompany[] | null
    production_countries: ProductionCountry[] | null
    spoken_languages: SpokenLanguage[] | null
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