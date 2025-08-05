from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
import os
from dotenv import load_dotenv

from app.database import init_db
from app.api import employees, training_programs, analytics, data_collection

# Load environment variables
load_dotenv()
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
    description="A comprehensive tool for analyzing training program effectiveness through data collection, performance tracking, and ROI reporting.",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
    description="A comprehensive tool for analyzing training effectiveness through data collection, analysis, and reporting",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual origins
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers
app.include_router(employees.router, prefix="/api")
app.include_router(training_programs.router, prefix="/api")
app.include_router(analytics.router, prefix="/api")
app.include_router(data_collection.router, prefix="/api")

# Mount static files and templates
try:
    app.mount("/static", StaticFiles(directory="static"), name="static")
except Exception:
    # Create static directory if it doesn't exist
    os.makedirs("static", exist_ok=True)
    app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="app/templates")

# Initialize database on startup
@app.on_event("startup")
async def startup_event():
    """Initialize database tables on startup"""
    init_db()

# Root endpoint - Dashboard
@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    """Main dashboard page"""
    return templates.TemplateResponse("dashboard.html", {"request": request})

# Additional web pages
@app.get("/employees", response_class=HTMLResponse)
async def employees_page(request: Request):
    """Employee management page"""
    return templates.TemplateResponse("employees.html", {"request": request})

@app.get("/training-programs", response_class=HTMLResponse)
async def training_programs_page(request: Request):
    """Training programs management page"""
    return templates.TemplateResponse("training_programs.html", {"request": request})

@app.get("/reports", response_class=HTMLResponse)
async def reports_page(request: Request):
    """Reports and analytics page"""
    return templates.TemplateResponse("reports.html", {"request": request})

@app.get("/data-collection", response_class=HTMLResponse)
async def data_collection_page(request: Request):
    """Data collection page"""
    return templates.TemplateResponse("data_collection.html", {"request": request})

# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "Training Effectiveness Analysis Tool",
        "version": "1.0.0"
    }

# API documentation redirect
@app.get("/docs")
async def docs_redirect():
    """Redirect to API documentation"""
    return {"message": "API documentation available at /api/docs"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)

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
