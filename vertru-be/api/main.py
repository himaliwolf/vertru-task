from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routers import router
from .db import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize database on startup
    await init_db()
    yield


# Create FastAPI app instance
app = FastAPI(
    title="Vertru Document Extractor",
    lifespan=lifespan,
    description="Document extraction service for audit compliance documents",
    version="1.0.0",
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Include the routers
app.include_router(router, prefix="/api/v1", tags=["documents"])


@app.get("/")
async def read_root():
    return {"message": "Welcome to Vertru Document Extractor API", "version": "1.0.0"}
