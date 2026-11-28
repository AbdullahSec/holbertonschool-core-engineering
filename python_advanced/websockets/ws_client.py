#!/usr/bin/env python3
"""Send one WebSocket message and return the reply."""

import asyncio

import websockets


async def connect_and_send(uri: str, text: str) -> str:
    """Exchange one message with a WebSocket server."""
    async with websockets.connect(uri) as websocket:
        await websocket.send(text)
        return await websocket.recv()


if __name__ == "__main__":
    uri = "ws://localhost:8765"
    response = asyncio.run(connect_and_send(uri, "Hello WebSocket"))
    print(response, end="")
