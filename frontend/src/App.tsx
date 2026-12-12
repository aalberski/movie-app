import { Header } from "./components/Header";
import { LetterboxdForm } from "./components/LetterboxdForm";
import { MovieList } from "./components/MovieList";
import { TMDBForm } from "./components/TMDBForm";

export default function App() {
  return <div>
    <Header/>
    <LetterboxdForm/>
    <TMDBForm/>
    <MovieList/>
  </div>
}