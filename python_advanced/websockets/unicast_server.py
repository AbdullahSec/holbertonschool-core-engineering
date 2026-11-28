#!/usr/bin/env python3
"""Send each WebSocket reply only to its sender."""

import asyncio

import websockets

connected_clients = set()


async def connection_handler(websocket):
    """Track a client and reply only to that client."""
    connected_clients.add(websocket)
    try:
        async for message in websocket:
            await websocket.send("U:" + message)
    finally:
        connected_clients.discard(websocket)


async def main():
    """Serve unicast responses on the loopback interface."""
    async with websockets.serve(connection_handler, "127.0.0.1", 8765):
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())
