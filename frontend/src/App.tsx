import { Footer } from "./components/Footer";
import { Header } from "./components/Header";
import { LetterboxdForm } from "./components/LetterboxdForm";
import { MovieForm } from "./components/MovieForm";
import { MovieList } from "./components/MovieList";
import { TMDBForm } from "./components/TMDBForm";

export default function App() {
  return <div className="p-4 flex flex-col gap-4">
    <Header/>
      <div className="flex flex-col gap-4">
        <h1 className="text-4xl font-semibold">Sync your data</h1>
        <h2 className="text-zinc-400">Placeholder text</h2>
        <div className="flex justify-center gap-8">
          <LetterboxdForm/>
          <TMDBForm/>
        </div>
        <div className="flex flex-col gap-4 px-8 py-6 rounded-2xl bg-zinc-800">
          <div className="flex justify-between">
            <span>Importing: matching titles on TMDB</span>
            <span>142 of 318</span>
          </div>
          <div className="w-full bg-zinc-600 rounded-full h-2">
            <div className="bg-amber-300 h-2 w-4"></div>
          </div>
          <span>2 titles not found. <a href="https://www.google.com" className="text-amber-300 underline hover:text-amber-400">Review them in your library</a></span>
        </div>
      </div>
    <Footer/>
  </div>
}