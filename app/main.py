from app.core.logging import setup_logging
from app.core.config import settings
from fastapi import FastAPI
from app.core.config import settings
from app.api.v1.routes.customers import router as customers_router


logger = setup_logging()

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version
)

logger.info("Falcon API is starting...")

@app.get("/health")
def health():
    logger.debug("Health check endpoint called")

    return {
        "status": "ok",
        "app": settings.app_name,
        "version": settings.app_version,
        "debug": settings.debug
    }


app.include_router(customers_router)

