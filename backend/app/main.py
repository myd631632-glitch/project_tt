from fastapi import FastAPI
from database import Base, engine
from routers.users import router as user_router

app = FastAPI()

app.include_router(user_router)

@app.get("/")
def root():
    return {"message": "FastAPI backend running!"}
