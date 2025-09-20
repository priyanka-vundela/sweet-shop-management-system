from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import create_tables
from app.api import auth, sweets

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize database tables on startup"""
    create_tables()
    yield

app = FastAPI(
    title="Sweet Shop Management System",
    description="A comprehensive API for managing a sweet shop's inventory and operations",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React app URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router)
app.include_router(sweets.router)

@app.get("/")
def root():
    """Root endpoint"""
    return {"message": "Welcome to Sweet Shop Management System API"}

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}
