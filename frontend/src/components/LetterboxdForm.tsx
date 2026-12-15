import { Button } from "./Button";

export function LetterboxdForm() {
    return <div className="flex flex-col gap-3.5 bg-zinc-800 rounded-2xl p-5">
        <h2 className="text-2xl font-bold">Upload a Letterboxd CSV</h2>
        <h3 className="text-zinc-400">Upload your ratings.csv or watched.csv file from your Letterboxd data export.</h3>
        <form className="flex flex-col gap-3.5">
            <div className="relative flex flex-col h-30 gap-2.5 items-center rounded p-8 transition-colors 
            border-2 border-zinc-400 hover:border-amber-300 focus-within:border-amber-300 border-dashed ">
                <span>Drop your CSV here, or choose a file</span>
                <input 
                    className="absolute inset-0 opacity-0 cursor-pointer"
                    type="file" name="file" accept=".csv" required 
                    aria-label="Choose a CSV "/>
            </div>
            <Button>
                Import movies
            </Button>
        </form>
    </div>
} 