from fastapi import FastAPI

from app.database import Base, engine
from app.routers import auth, users

# Creates the SQLite file + tables on first run if they don't exist yet.
# For a real project, swap this for Alembic migrations once the schema
# starts changing after data already exists.
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Auth Demo Service")

app.include_router(auth.router)
app.include_router(users.router)


@app.get("/")
def root():
    return {"status": "ok"}
