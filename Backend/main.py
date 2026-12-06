import logging
import os
from logging.handlers import RotatingFileHandler

from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()

APP_NAME = os.getenv("APP_NAME", "API")
APP_MESSAGE = os.getenv("APP_MESSAGE", "Hello")
# Version = Jenkins build number (set by docker-compose). "dev" when run locally.
APP_VERSION = os.getenv("APP_VERSION", "dev")

LOG_FILE = "app.log"
MAX_BYTES = 5 * 1024 * 1024  # 5 MB

logger = logging.getLogger("app")
logger.setLevel(logging.INFO)
logger.handlers.clear()
logger.propagate = False

file_handler = RotatingFileHandler(LOG_FILE, maxBytes=MAX_BYTES, backupCount=1)
file_handler.setFormatter(
    logging.Formatter("%(asctime)s | %(levelname)s | %(message)s", "%Y-%m-%d %H:%M:%S")
)
logger.addHandler(file_handler)

app = FastAPI(title=APP_NAME)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def log_requests(request: Request, call_next):
    msg = f"{request.method} {request.url.path}"
    print(msg, flush=True)
    logger.info(msg)
    response = await call_next(request)
    msg = f"{request.method} {request.url.path} -> {response.status_code}"
    print(msg, flush=True)
    logger.info(msg)
    return response


@app.get("/api/greet")
def greet():
    print("Greet endpoint called", flush=True)
    logger.info("Greet endpoint called")
    return {
        "app_name": APP_NAME,
        "message": APP_MESSAGE,
        "version": APP_VERSION,
    }


@app.get("/api/info")
def info():
    print("Info endpoint called", flush=True)
    logger.info("Info endpoint called")
    return {
        "app_name": APP_NAME,
        "status": "ok",
        "detail": f"{APP_NAME} is running",
        "version": APP_VERSION,
    }


@app.get("/api/health")
def health():
    print("Health endpoint called", flush=True)
    logger.info("Health endpoint called")
    return {
        "status": "healthy",
        "app_name": APP_NAME,
        "version": APP_VERSION,
    }
