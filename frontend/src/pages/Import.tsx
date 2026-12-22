import { LetterboxdForm } from "../components/LetterboxdForm";
import { TMDBForm } from "../components/TMDBForm";

export default function Import(){
  return <div className="flex justify-center gap-8">
    <LetterboxdForm/>
    <TMDBForm/>
  </div>
}