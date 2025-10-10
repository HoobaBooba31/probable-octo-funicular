from fastapi import FastAPI
from api_req import main_fetch
import httpx

app = FastAPI()

@app.post("/api_request")
async def api_request(model_name, input_data):
    # Example usage of an API request function
    async with httpx.AsyncClient() as client:

    response = main_fetch(url="https://api.example.com/data", method="GET")
    return {"message": response}