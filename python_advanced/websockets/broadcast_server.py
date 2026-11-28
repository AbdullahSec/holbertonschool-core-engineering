#!/usr/bin/env python3
"""Broadcast each WebSocket message to connected clients."""

import asyncio

import websockets
from websockets.exceptions import ConnectionClosed

connected_clients = set()


async def connection_handler(websocket):
    """Track a client and relay its messages to all clients."""
    connected_clients.add(websocket)
    try:
        async for message in websocket:
            for client in tuple(connected_clients):
                try:
                    await client.send("B:" + message)
                except ConnectionClosed:
                    connected_clients.discard(client)
    finally:
        connected_clients.discard(websocket)


async def main():
    """Serve broadcast messages on the loopback interface."""
    async with websockets.serve(connection_handler, "127.0.0.1", 8765):
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())
