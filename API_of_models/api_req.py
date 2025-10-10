import httpx
import asyncio
import json
import uuid


async def main_fetch(**kwargs):
    url = kwargs.get("url")
    headers = kwargs.get("headers", {})
    payload = kwargs.get("payload", {})
    method = kwargs.get("method", "GET").upper()

    async with httpx.AsyncClient(verify="", timeout=30) as client:
        if method == "POST":
            response = client.post(url=url, headers=headers, json=payload)
        else:
            response = client.get(url=url, headers=headers, params=payload)
    return response.json()


async def get_token(**kwargs):
    url = kwargs.get("url")
    headers = kwargs.get("headers", {})
    payload = kwargs.get("payload", {})
    method = kwargs.get("method", "POST").upper()
    async with httpx.AsyncClient(verify=False) as client:
        if method == "POST":
            response = await client.post(url=url, headers=headers, data=payload)
        else:
            response = await client.get(url=url, headers=headers, params=payload)
    return response.json()


if __name__=='__main__':
    # asyncio.run(any_bot_answer())
    pass





        

