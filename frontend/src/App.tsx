import { Footer } from "./components/Footer";
import { Header } from "./components/Header";
import { LetterboxdForm } from "./components/LetterboxdForm";
import { MovieList } from "./components/MovieList";
import { TMDBForm } from "./components/TMDBForm";
import { MovieProvider } from "./context/MovieContext";

export default function App() {
  return <div className="p-4 flex flex-col gap-4">
    <MovieProvider>
      <Header/>
        <div className="flex flex-col gap-4">
          <div className="flex justify-center gap-8">
            <LetterboxdForm/>
            <TMDBForm/>
          </div>
          <MovieList/>
        </div>
      <Footer/>
    </MovieProvider>
  </div>
}