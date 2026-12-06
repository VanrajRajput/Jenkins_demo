import { useEffect, useState } from 'react'

const API_URL = import.meta.env.VITE_API_URL

function HealthPage() {
  const [data, setData] = useState(null)
  const [error, setError] = useState('')

  useEffect(() => {
    fetch(`${API_URL}/api/health`)
      .then((res) => res.json())
      .then(setData)
      .catch(() => setError('Could not reach backend'))
  }, [])

  return (
    <section>
      <h2>Health API</h2>
      {error && <p className="error">{error}</p>}
      {data && (
        <div>
          <p>Status: {data.status}</p>
          <p>App: {data.app_name}</p>
        </div>
      )}
      {!data && !error && <p>Loading...</p>}
    </section>
  )
}

export default HealthPage
