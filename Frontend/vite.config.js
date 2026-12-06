import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

// Where /api requests go.
// On your laptop: http://localhost:8000
// In Docker: docker-compose.yml sets API_PROXY_TARGET=http://backend:8000
const apiTarget = process.env.API_PROXY_TARGET || 'http://localhost:8000'

const apiProxy = {
  '/api': {
    target: apiTarget,
    changeOrigin: true,
  },
}

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  server: { proxy: apiProxy },   // used by "npm run dev"
  preview: { proxy: apiProxy },  // used by "npm run preview" (Docker)
})
