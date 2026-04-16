from fastapi import FastAPI
from app.routes import router

app = FastAPI(title="Core Transaction Engine")

app.include_router(router)
