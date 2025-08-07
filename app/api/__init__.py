from .employees import router as employees_router
from .training_programs import router as training_programs_router
from .performance import router as performance_router
from .engagement import router as engagement_router
from .roi_metrics import router as roi_metrics_router
from .analytics import router as analytics_router
from .auth import router as auth_router

__all__ = [
    "employees_router",
    "training_programs_router",
    "performance_router",
    "engagement_router",
    "roi_metrics_router",
    "analytics_router",
    "auth_router"
]