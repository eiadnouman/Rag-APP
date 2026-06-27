from fastapi import FastAPI ,APIRouter
import os
base_router = APIRouter(
    prefix="/api/v1",
    tags=["api_v1"],)
@base_router.get("/")
def welcome():
    app_name = os.getenv("APP.NAME")
    app_version = os.getenv("APP.VERSION")

    return {"message": f"Welcome to {app_name} (v{app_version})!"}
