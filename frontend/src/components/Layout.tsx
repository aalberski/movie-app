import { Outlet } from "react-router";
import { Header } from "./Header";
import { Footer } from "./Footer";

export function Layout() {
    return <div className="p-4 flex flex-col gap-4">
        <Header/>
        <main className="px-10">
            <Outlet/>
        </main>
        <Footer/>
    </div>
}