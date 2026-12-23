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

export type Recommendation = {
    id: number
    title: string
    overview: string
    poster_path: string | null
    backdrop_path: string | null
    release_date: string
    vote_average: number
    vote_count: number
    popularity: number
    genre_ids: number[]
    original_language: string
    adult: boolean
}

type Context = {
    movies: Movie[]
    refreshMovies: () => Promise<void>
    resetData: () => void
    getRecommendations: (movieID: number) => Promise<Recommendation[]>
    getAllRecommendations: (minimumRating: number) => Promise<Recommendation[]>
}

type MovieProviderProps = {
    children: ReactNode
}

export const MovieContext = createContext<null | Context>(null)

export function MovieProvider({children}: MovieProviderProps){
    const [movies, setMovies] = useState<Movie[]>([])


    async function getRecommendations(movieId: number): Promise<Recommendation[]> {
        try{
            const response = await fetch(`/api/tmdb/recommendation/${movieId}`)
            if(!response.ok) throw new Error(`HTTP Error! status: ${response.status}`)
            const data = await response.json()
            const watched = new Set(movies.map(m => m.tmdb_id))
            return (data.results as Recommendation[])
            // Sort by popularity
            .sort((a, b) => b.popularity - a.popularity)
            // Skip watched movies
            .filter(rec => !watched.has(rec.id))

        } catch (err) {
            console.error(err)
            return []
        }
    }

    async function getAllRecommendations(minimumRating: number): Promise<Recommendation[]> {
        try{
            const topMovies = movies
            .filter(m => m.user_rating !== null)
            .toSorted((a, b) => (b.user_rating! - a.user_rating!) || (b.popularity ?? 0) - (a.popularity ?? 0))
            .slice(0, 10)

            const results = await Promise.all(
                topMovies.map(m => getRecommendations(m.tmdb_id))
            )

            const allRecs = results
            .flat()
            .sort((a, b) => b.popularity - a.popularity)
            .filter(rec => rec.vote_average > minimumRating)

            return allRecs

        } catch (err) {
            console.error(err)
            return []
        }
    }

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

    return <MovieContext value={{movies, getRecommendations, getAllRecommendations, refreshMovies, resetData}}>{children}</MovieContext>
}

export function useMovieContext(){
    const movieContext = useContext(MovieContext)
    if(movieContext === null) throw new Error("Null context")
    return movieContext
}