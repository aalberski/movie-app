import { Button } from "./Button";

export function Header() {
    return <header className="flex items-center justify-between text-amber-300 pb-4 border-b border-b-zinc-400">
        <h1 className="font-bold text-3xl">Movie App</h1>
        <nav>
            <ul className="flex gap-2.5">
                <li><Button variant="secondary">Import</Button></li>
                <li><Button variant="secondary">Library</Button></li>
                <li><Button variant="secondary">Stats</Button></li>
                <li><Button variant="secondary">For you</Button></li>
            </ul>
        </nav>
    </header> 
}