# Node image (Vite needs Node 20.19+ or 22.12+)
FROM node:22-alpine

WORKDIR /app

# Install packages first (cached if package files did not change)
COPY package.json package-lock.json ./
RUN npm ci

# Copy the source code
COPY . .

# Values baked into the build.
# VITE_API_URL is empty on purpose: the browser calls /api/... on the same server,
# and the Vite proxy sends it to the backend.
ARG VITE_API_URL=""
ARG VITE_APP_NAME="Jenkins Demo"
ENV VITE_API_URL=$VITE_API_URL \
    VITE_APP_NAME=$VITE_APP_NAME

# Build creates static files in /app/dist
RUN npm run build

# vite preview listens on 4173 (docker-compose maps VM port 80 -> 4173)
EXPOSE 4173

# Serve the built files. 0.0.0.0 means "accept requests from outside the container"
CMD ["npx", "vite", "preview", "--host", "0.0.0.0", "--port", "4173"]
