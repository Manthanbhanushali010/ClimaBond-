from fastapi import FastAPI

from . import models
from .database import engine
from .routers import predict

models.Base.metadata.create_all(bind=engine)


app = FastAPI()

app.include_router(predict.router)


@app.get("/health")
def read_root():
    return {"status": "ok"}
