import { Header } from "./components/Header";
import { LetterboxdForm } from "./components/LetterboxdForm";
import { MovieList } from "./components/MovieList";
import { TMDBForm } from "./components/TMDBForm";

export default function App() {
  return <div className="max-w-2xl mx-auto p-4 flex flex-col gap-4">
    <Header/>
    <LetterboxdForm/>
    <TMDBForm/>
    <MovieList/>
  </div>
}