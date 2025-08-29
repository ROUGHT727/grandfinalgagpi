import asyncio
import json
import websockets
from fastapi import FastAPI

app = FastAPI()

# Store latest data
latest_data = {
    "gear": [],
    "seeds": [],
    "cosmetics": [],
    "eggs": [],
    "honey": [],
    "weather": {}
}

# Background task: listen to WebSocket
async def websocket_listener():
    uri = "wss://ws.growagardenpro.com/"
    while True:
        try:
            async with websockets.connect(uri) as ws:
                print("✅ Connected to GAG WebSocket")
                async for msg in ws:
                    data = json.loads(msg)
                    if data.get("type") and "data" in data:
                        latest_data.update(data["data"])
        except Exception as e:
            print(f"⚠️ WebSocket error: {e}, retrying in 5s...")
            await asyncio.sleep(5)

# Start listener when API starts
@app.on_event("startup")
async def startup_event():
    asyncio.create_task(websocket_listener())


# ----------------- ENDPOINTS -----------------
@app.get("/")
def health():
    return {"status": "ok"}

@app.get("/seeds")
def get_seeds():
    return latest_data["seeds"]

@app.get("/gear")
def get_gear():
    return latest_data["gear"]

@app.get("/cosmetics")
def get_cosmetics():
    return latest_data["cosmetics"]

@app.get("/eggs")
def get_eggs():
    return latest_data["eggs"]

@app.get("/eventshop")
def get_eventshop():
    return latest_data["honey"]

@app.get("/weather")
def get_weather():
    return latest_data["weather"]

@app.get("/alldata")
def get_all():
    return latest_data