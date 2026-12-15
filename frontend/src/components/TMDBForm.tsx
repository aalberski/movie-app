import { Button } from "./Button";

export function TMDBForm() {
    return <div className="flex flex-col gap-3.5 bg-zinc-800 rounded-2xl p-5">
        <h2 className="text-2xl font-bold">Connect your TMDB account</h2>
        <h3 className="text-zinc-400">Sign in on TMDB, approve access, then pull in the movies you have rated.</h3>
        <form className="flex flex-col gap-3.5">
            <div className="relative flex justify-center items-center rounded-2xl p-8 bg-zinc-900 ">
                Status: not connected
            </div>
            <Button>
                Connect TMDB
            </Button>
        </form>
    </div>
} 