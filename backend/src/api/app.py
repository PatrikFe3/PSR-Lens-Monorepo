"""FastAPI app for the design backend.

Run from the backend folder:  uvicorn src.api.app:app --reload
Then open http://127.0.0.1:8000/docs
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from src.api.routes import router
from src.api.users import router as users_router
from src.api.health import router as health_router

from src.api.library import router as library_router
from src.config.paths import LIBRARY_DIR

app = FastAPI(title='AI 3D Print Assistant - backend', version='0.2.0')
app.add_middleware(CORSMiddleware, allow_origins=['*'], allow_methods=['*'], allow_headers=['*'])
app.include_router(router)
app.include_router(health_router)
app.include_router(users_router)
app.include_router(library_router)
app.mount("/library/files", StaticFiles(directory=LIBRARY_DIR), name="library-files")
