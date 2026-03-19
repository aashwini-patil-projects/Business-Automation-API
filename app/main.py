from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routes import jobs_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Business Automation API",
    description="Automated CSV processing with data cleaning, analytics, and reporting",
    version="1.0.0"
)

# CORS middleware for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(jobs_router)

@app.get("/")
def root():
    return {"message": "Business Automation API", "status": "running"}

@app.get("/health")
def health():
    return {"status": "healthy"}
