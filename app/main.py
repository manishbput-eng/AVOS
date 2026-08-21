from fastapi import FastAPI

from app.routes.auth import router as auth_router
from app.routes.login import router as login_router
from app.routes.project import router as project_router

app = FastAPI(
    title="AVOS Backend",
    version="1.0.0"
)

app.include_router(auth_router)
app.include_router(login_router)
app.include_router(project_router)

@app.get("/")
def home():
    return {"message": "AVOS Backend Running"}
