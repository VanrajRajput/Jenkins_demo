# Small official Python image
FROM python:3.12-slim

# Do not write .pyc files, and print logs right away
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# All app files go in /app inside the container
WORKDIR /app

# Install packages first (Docker caches this layer if requirements.txt did not change)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the app code
COPY . .

# The API listens on port 8000
EXPOSE 8000

# Start the API. 0.0.0.0 means "accept requests from outside the container"
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
