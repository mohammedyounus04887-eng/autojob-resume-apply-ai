from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import router as api_router
from app.core.database import engine, Base # <--- Add this import

# --- Add this line to create your database tables automatically ---
Base.metadata.create_all(bind=engine)

app = FastAPI(title="AutoJob AI Ecosystem", version="2.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api")

@app.get("/")
def health_check():
    return {"status": "online", "engine": "FastAPI + LangGraph Multi-Agent Stack"}