"""WebSocket endpoint for real-time communication"""

from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends
from typing import Dict, Set, Any
import json
import asyncio

from app.utils.logger import get_logger

router = APIRouter()
logger = get_logger(__name__)


class ConnectionManager:
    """Manages WebSocket connections"""

    def __init__(self):
        self.active_connections: Dict[int, Set[WebSocket]] = {}
        self.book_subscriptions: Dict[int, Set[WebSocket]] = {}

    async def connect(self, websocket: WebSocket, user_id: int = None):
        """Accept and register a new WebSocket connection"""
        await websocket.accept()
        if user_id:
            if user_id not in self.active_connections:
                self.active_connections[user_id] = set()
            self.active_connections[user_id].add(websocket)
        logger.info(f"WebSocket connected. User: {user_id}")

    def disconnect(self, websocket: WebSocket, user_id: int = None):
        """Remove a WebSocket connection"""
        if user_id and user_id in self.active_connections:
            self.active_connections[user_id].discard(websocket)
            if not self.active_connections[user_id]:
                del self.active_connections[user_id]
        logger.info(f"WebSocket disconnected. User: {user_id}")

    async def send_personal_message(self, message: Dict[str, Any], user_id: int):
        """Send message to a specific user"""
        if user_id in self.active_connections:
            for connection in self.active_connections[user_id]:
                try:
                    await connection.send_json(message)
                except Exception as e:
                    logger.error(f"Error sending message to user {user_id}: {e}")

    async def broadcast(self, message: Dict[str, Any]):
        """Broadcast message to all connected users"""
        for user_id, connections in self.active_connections.items():
            for connection in connections:
                try:
                    await connection.send_json(message)
                except Exception as e:
                    logger.error(f"Error broadcasting message: {e}")

    def subscribe_to_book(self, websocket: WebSocket, book_id: int):
        """Subscribe to book processing updates"""
        if book_id not in self.book_subscriptions:
            self.book_subscriptions[book_id] = set()
        self.book_subscriptions[book_id].add(websocket)

    def unsubscribe_from_book(self, websocket: WebSocket, book_id: int):
        """Unsubscribe from book updates"""
        if book_id in self.book_subscriptions:
            self.book_subscriptions[book_id].discard(websocket)

    async def notify_book_progress(self, book_id: int, progress: Dict[str, Any]):
        """Notify subscribers about book processing progress"""
        if book_id in self.book_subscriptions:
            message = {
                "type": "book_progress",
                "book_id": book_id,
                "data": progress,
            }
            for connection in self.book_subscriptions[book_id]:
                try:
                    await connection.send_json(message)
                except Exception as e:
                    logger.error(f"Error notifying book progress: {e}")


# Global connection manager
manager = ConnectionManager()


@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket endpoint for real-time updates"""
    user_id = None
    try:
        # Get user_id from query params or token
        await websocket.accept()

        # Simple ping-pong for connection alive
        while True:
            data = await websocket.receive_text()
            try:
                message = json.loads(data)
                message_type = message.get("type")

                if message_type == "ping":
                    await websocket.send_json({"type": "pong"})
                elif message_type == "auth":
                    user_id = message.get("user_id")
                    await manager.connect(websocket, user_id)
                elif message_type == "subscribe_book":
                    book_id = message.get("book_id")
                    manager.subscribe_to_book(websocket, book_id)
                elif message_type == "unsubscribe_book":
                    book_id = message.get("book_id")
                    manager.unsubscribe_from_book(websocket, book_id)

            except json.JSONDecodeError:
                logger.error("Invalid JSON received")
                continue

    except WebSocketDisconnect:
        manager.disconnect(websocket, user_id)
    except Exception as e:
        logger.error(f"WebSocket error: {e}")
        manager.disconnect(websocket, user_id)


@router.websocket("/ws/book/{book_id}")
async def book_websocket(websocket: WebSocket, book_id: int):
    """WebSocket endpoint specifically for book updates"""
    await manager.connect(websocket)
    manager.subscribe_to_book(websocket, book_id)

    try:
        while True:
            data = await websocket.receive_text()
            # Handle any client messages if needed
            logger.debug(f"Received: {data}")

    except WebSocketDisconnect:
        manager.unsubscribe_from_book(websocket, book_id)
        manager.disconnect(websocket)
