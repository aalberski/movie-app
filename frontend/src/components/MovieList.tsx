import { Button } from "./Button";

async function resetData() {
    try {
        const response = await fetch("/api/data/reset", {method: "DELETE"});
        if(!response.ok) throw new Error(`HTTP Error! status: ${response.status}`)
    } catch(err){
        console.error(err)
    }
}

export function MovieList() {
    return <div className="flex gap-3">
        <Button onClick={resetData} variant="ghost-destructive">Reset data</Button>
    </div>
}

