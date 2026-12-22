import { useEffect, useState } from "react";
import { Button } from "./Button";
import { useMovieContext } from "../context/MovieContext";

export function TMDBForm() {
    const [status, setStatus]= useState(false)
    const [isImporting, setIsImporting] = useState(false)
    const { refreshMovies } = useMovieContext()


    useEffect(() =>{
        async function checkStatus() {
            try {
                const res = await fetch("/api/tmdb/status");
                if(!res.ok) throw new Error(`HTTP Error! status: ${res.status}`);
                const data = await res.json();
                setStatus(data.connected);
            } catch (err) {
                console.error(err);
            }
        }
        checkStatus();
    }, []);

    function connectTMDB() { 
        window.location.href = "/api/tmdb/getToken"
    }

    async function syncTMDB(){
        setIsImporting(true)
        try {
            const res = await fetch("/api/tmdb/syncTMDB", {method: "POST"});
            if(!res.ok) throw new Error(`HTTP Error! status: ${res.status}`);
            await refreshMovies()
        } catch (err){
            console.error(err)
        } finally{
            setIsImporting(false)
        }

    }

    return <div className="flex flex-col gap-3.5 bg-zinc-800 rounded-2xl p-5">
        <h2 className="text-2xl font-bold">Connect your TMDB account</h2>
        <h3 className="text-zinc-400">Sign in on TMDB, approve access, then pull in the movies you have rated.</h3>
        <form className="flex flex-col gap-3.5">
            <div className="relative flex justify-center items-center rounded-2xl h-30 p-8 bg-zinc-900 ">
                {status === true ? 
                    (<span className="text-green-700">Status: Connected</span>):
                    (<span className="text-red-500">Status: Disconnected</span>)
                }
            </div>
            {status !== true ?
                <Button type="button" onClick={connectTMDB}>Connect TMDB</Button>:
                <Button loading={isImporting} type="button" onClick={syncTMDB}>{isImporting ? "Syncing..." : "Sync TMDB"}</Button>
            }
        </form>
    </div>
} 