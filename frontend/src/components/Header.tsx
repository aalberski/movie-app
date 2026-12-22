import { NavLink } from "react-router"

export function Header() {

    const linkClass = ({ isActive }: { isActive: boolean}) =>
        `rounded px-2 py-1 transition-colors ${isActive
            ? "bg-amber-300 text-zinc-900"
            : "bg-zinc-700 text-zinc-400 hover:bg-zinc-600"
        }`

    return <header className="flex items-center justify-between text-amber-300 pb-4 border-b border-b-zinc-400">
        <NavLink to="/">
            <h1 className="font-bold text-3xl">Movie App</h1>
        </NavLink>
        <nav>
            <ul className="flex gap-2.5">
                <li><NavLink to="/import" className={linkClass}>Import</NavLink></li>
                <li><NavLink to="/library" className={linkClass}>Library</NavLink></li>
                <li><NavLink to="/stats" className={linkClass}>Stats</NavLink></li>
                <li><NavLink to="/foryou" className={linkClass}>For you</NavLink></li>
            </ul>
        </nav>
    </header> 
}