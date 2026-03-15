import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.ai_query import router as ai_router
from app.routes.analytics import router as analytics_router
from app.routes.dataset import router as dataset_router
from app.routes.upload import router as upload_router

app = FastAPI(title="AI Data Analyst API", version="1.0.0")

cors_origins = [
    origin.strip()
    for origin in os.getenv(
        "CORS_ORIGINS",
        "http://localhost:5173,http://127.0.0.1:5173,https://your-netlify-site.netlify.app",
    ).split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(dataset_router, prefix="/api")
app.include_router(analytics_router, prefix="/api")
app.include_router(ai_router, prefix="/api")
app.include_router(upload_router, prefix="/api")


@app.get("/health")
def health():
    return {"status": "ok"}