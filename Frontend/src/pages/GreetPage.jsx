import { useEffect, useState } from 'react'

const API_URL = import.meta.env.VITE_API_URL

function GreetPage() {
  const [data, setData] = useState(null)
  const [error, setError] = useState('')

  useEffect(() => {
    fetch(`${API_URL}/api/greet`)
      .then((res) => res.json())
      .then(setData)
      .catch(() => setError('Could not reach backend'))
  }, [])

  return (
    <section>
      <h2>Greet API</h2>
      {error && <p className="error">{error}</p>}
      {data && (
        <div>
          <p>App: {data.app_name}</p>
          <p>Message: {data.message}</p>
          <p>Version: {data.version}</p>
        </div>
      )}
      {!data && !error && <p>Loading...</p>}
    </section>
  )
}

export default GreetPage
