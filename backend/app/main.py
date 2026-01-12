from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from typing import Dict, Set
import json
from datetime import datetime

from app.database import engine, Base
from app.config import settings

app = FastAPI(title="Chat API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ConnectionManager:
    def __init__(self):
        self.active_connections: Dict[str, WebSocket] = {}

    async def connect(self, websocket: WebSocket, username: str):
        await websocket.accept()
        self.active_connections[username] = websocket
        await self.broadcast_user_list()

    def disconnect(self, username: str):
        if username in self.active_connections:
            del self.active_connections[username]

    async def send_personal_message(self, message: dict, username: str):
        if username in self.active_connections:
            await self.active_connections[username].send_json(message)

    async def broadcast(self, message: dict, exclude: str = None):
        for username, connection in self.active_connections.items():
            if username != exclude:
                await connection.send_json(message)

    async def broadcast_user_list(self):
        user_list = list(self.active_connections.keys())
        await self.broadcast({
            "type": "user_list",
            "users": user_list
        })

manager = ConnectionManager()

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.get("/")
async def root():
    return {"message": "Chat API is running"}

@app.websocket("/ws/{username}")
async def websocket_endpoint(websocket: WebSocket, username: str):
    await manager.connect(websocket, username)

    join_message = {
        "type": "system",
        "message": f"{username} a rejoint le chat",
        "timestamp": datetime.now().isoformat()
    }
    await manager.broadcast(join_message, exclude=username)

    try:
        while True:
            data = await websocket.receive_json()
            message_type = data.get("type")

            if message_type == "public":
                broadcast_message = {
                    "type": "public",
                    "username": username,
                    "message": data.get("message"),
                    "timestamp": datetime.now().isoformat()
                }
                await manager.broadcast(broadcast_message)

            elif message_type == "private":
                private_message = {
                    "type": "private",
                    "from": username,
                    "message": data.get("message"),
                    "timestamp": datetime.now().isoformat()
                }
                to_user = data.get("to")
                await manager.send_personal_message(private_message, to_user)
                await manager.send_personal_message(private_message, username)

    except WebSocketDisconnect:
        manager.disconnect(username)
        leave_message = {
            "type": "system",
            "message": f"{username} a quitté le chat",
            "timestamp": datetime.now().isoformat()
        }
        await manager.broadcast(leave_message)
        await manager.broadcast_user_list()
