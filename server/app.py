from fastapi import FastAPI
from database import models_req
import httpx
import asyncio

app = FastAPI()


@app.post("/creating_user_account")
async def create_user_account(user_id: int):
    models_req.add_user(telegram_id=user_id)
    return {"message": "User account created successfully."}


@app.get("/creating_db")
async def create_db():
    if await models_req.init_db():
        return {"message": "Database initialized successfully."}
    else:
        return {"message": "Database already exists."}

@app.get("/picking_model")
async def picking_model(model_name: str):
    model = await models_req.get_model_by_name(model_name=model_name)
    if model:
        return {"model": model}
    else:
        return {"message": "Model not found."}