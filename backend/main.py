from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging
logging.basicConfig(level=logging.INFO)

app = FastAPI()

# Allow frontend (Vite)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # later restrict in prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Backend is running 🚀"}

@app.get("/api/data")
def get_data():
    return {"data": "Hello from FastAPI"}

@app.get("/health")
def health():
    return {"status": "ok"}