from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.config import settings
from app.models.database import engine, Base
from app.api import (
    employees_router,
    training_programs_router,
    performance_router,
    engagement_router,
    roi_metrics_router,
    analytics_router
)

# Create database tables
Base.metadata.create_all(bind=engine)

# Create FastAPI app
app = FastAPI(
    title="Training Effectiveness Analysis Tool",
    description="A comprehensive tool for analyzing training effectiveness through data collection, analysis, and reporting",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(employees_router)
app.include_router(training_programs_router)
app.include_router(performance_router)
app.include_router(engagement_router)
app.include_router(roi_metrics_router)
app.include_router(analytics_router)


@app.get("/")
def read_root():
    """Root endpoint"""
    return {
        "message": "Training Effectiveness Analysis Tool API",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "employees": "/api/employees",
            "training_programs": "/api/training-programs",
            "performance": "/api/performance",
            "engagement": "/api/engagement",
            "roi_metrics": "/api/roi-metrics",
            "analytics": "/api/analytics"
        }
    }


@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": "2024-01-01T00:00:00Z"}


@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """Custom exception handler"""
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail, "status_code": exc.status_code}
    )


@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """General exception handler"""
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error", "status_code": 500}
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.debug
    )