"""FastAPI entry point."""
from fastapi import FastAPI
from app.controllers.auth_controller import router as auth_router
from app.database import init_db

app = FastAPI()

@app.on_event("startup")
def startup_event():
    """Initialize database on startup."""
    try:
        init_db()
    except Exception as e:
        print(f"Database initialization failed: {e}")
        print("API will still run, but database operations will fail.")

# Include routers
app.include_router(auth_router)

@app.get("/")
def read_root():
    return {"status": "ok"}



