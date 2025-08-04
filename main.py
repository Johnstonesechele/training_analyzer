import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os

from app.core.config import settings
from app.api.routes import api_router
from app.dashboard.dashboard import create_dashboard

# Create FastAPI app
app = FastAPI(
    title="Training Effectiveness Analysis Tool",
    description="A comprehensive tool for analyzing training effectiveness through data collection and reporting",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(api_router, prefix="/api")

# Create and mount dashboard
dashboard = create_dashboard()
app.mount("/dashboard", dashboard)

# Serve static files (optional)
# app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def root():
    return {
        "message": "Training Effectiveness Analysis Tool",
        "version": "1.0.0",
        "endpoints": {
            "api": "/api",
            "dashboard": "/dashboard",
            "docs": "/docs"
        }
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )