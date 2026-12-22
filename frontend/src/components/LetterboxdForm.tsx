import { useState, type SubmitEventHandler } from "react";
import { Button } from "./Button";
import { useMovieContext } from "../context/MovieContext";

export function LetterboxdForm() {
    const placeholder = "Drop your CSV here, or choose a file"
    const [fileName, setFileName] = useState(placeholder)
    const [isImporting, setIsImporting] = useState(false)

    const { refreshMovies } = useMovieContext()

    const submitForm: SubmitEventHandler<HTMLFormElement> = (e) => {
        e.preventDefault()

        const formData = new FormData(e.currentTarget);

        uploadCSV(formData)

    }

    async function uploadCSV(fileData: any) {
        setIsImporting(true)
        try{
            const response = await fetch("/api/letterboxd/uploadCSV", {method: "POST", body: fileData})
            const result = await response.json()
            console.log("Success: ", result)
            await refreshMovies()
        }catch(err){
            console.error(err)
        }finally{
            setIsImporting(false)
        }
    }

    return <div className="flex flex-col gap-3.5 bg-zinc-800 rounded-2xl p-5">
        <h2 className="text-2xl font-bold">Upload a Letterboxd CSV</h2>
        <h3 className="text-zinc-400">Upload your ratings.csv or watched.csv file from your <a href="https://letterboxd.com/data/export/" className="underline hover:text-zinc-200">Letterboxd data export</a>.</h3>
        <form onSubmit={submitForm} className="flex flex-col gap-3.5">
            <div className="relative flex flex-col h-30 gap-2.5 items-center rounded p-8 transition-colors 
            border-2 border-zinc-400 hover:border-amber-300 focus-within:border-amber-300 border-dashed ">
                <span>{fileName}</span>
                <input
                    disabled={isImporting}
                    onChange={(e) => setFileName(e.target.files?.[0]?.name ?? placeholder)}
                    className="absolute inset-0 opacity-0 cursor-pointer"
                    type="file" name="file" accept=".csv" required 
                    aria-label="Choose a CSV "/>
            </div>
            <Button type="submit" loading={isImporting}>{isImporting ? "Importing..." : "Import movies"}</Button>
        </form>
    </div>
} 