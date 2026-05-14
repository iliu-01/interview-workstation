"""FastAPI application entry point."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from database import engine, Base
from routers.auth_router import router as auth_router
from routers.app_router import router as app_router
from routers.admin_router import router as admin_router

Base.metadata.create_all(bind=engine)

# Ensure `role` column exists (migration for databases created before this feature)
with engine.connect() as conn:
    result = conn.execute(text("PRAGMA table_info(users)"))
    columns = [row[1] for row in result]
    if "role" not in columns:
        conn.execute(text("ALTER TABLE users ADD COLUMN role VARCHAR(20) DEFAULT 'user'"))
        conn.commit()

app = FastAPI(title="Interview Workbench API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(app_router)
app.include_router(admin_router)


@app.get("/api/health")
def health():
    return {"status": "ok"}
