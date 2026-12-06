import { Link, Route, Routes } from 'react-router-dom'
import './App.css'
import GreetPage from './pages/GreetPage'
import HealthPage from './pages/HealthPage'
import InfoPage from './pages/InfoPage'

const APP_NAME = import.meta.env.VITE_APP_NAME

function App() {
  return (
    <div className="app">
      <header>
        <h1>{APP_NAME}</h1>
        <nav>
          <Link to="/">Greet</Link>
          <Link to="/info">Info</Link>
          <Link to="/health">Health</Link>
        </nav>
      </header>

      <main>
        <Routes>
          <Route path="/" element={<GreetPage />} />
          <Route path="/info" element={<InfoPage />} />
          <Route path="/health" element={<HealthPage />} />
        </Routes>
      </main>
    </div>
  )
}

export default App
