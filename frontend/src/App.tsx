import { BrowserRouter, Routes, Route } from "react-router";
import { Layout } from "./components/Layout";
import { MovieProvider } from "./context/MovieContext";
import Home from "./pages/Home";
import Import from "./pages/Import";
import Library from "./pages/Library";
import Stats from "./pages/Stats";
import Recommendations from "./pages/Recommendations";

export default function App() {
  return (
    <BrowserRouter>
      <MovieProvider>
        <Routes>
          <Route element={<Layout/>}>
            <Route index element={<Home/>}/>
            <Route path="import" element={<Import/>}/>
            <Route path="library" element={<Library/>}/>
            <Route path="stats" element={<Stats/>}/>
            <Route path="recs" element={<Recommendations/>}/>
          </Route>
        </Routes>
      </MovieProvider>
    </BrowserRouter>
  )
}