#!/usr/bin/env python3
"""Serve an HTTP page and a WebSocket echo endpoint."""

from pathlib import Path

from starlette.applications import Starlette
from starlette.responses import FileResponse, HTMLResponse
from starlette.routing import Route, WebSocketRoute
from starlette.websockets import WebSocketDisconnect

HERE = Path(__file__).resolve().parent


async def homepage(request):
    """Return the required project heading."""
    return HTMLResponse("<h1>WebSocket Echo</h1>")


async def chat_page(request):
    """Serve the browser client."""
    return FileResponse(HERE / "index.html")


async def chat_script(request):
    """Serve the client JavaScript."""
    return FileResponse(HERE / "chat.js")


async def chat_style(request):
    """Serve the client stylesheet."""
    return FileResponse(HERE / "style.css")


async def websocket_endpoint(websocket):
    """Echo text until the client disconnects."""
    await websocket.accept()
    try:
        while True:
            message = await websocket.receive_text()
            await websocket.send_text(message)
    except WebSocketDisconnect:
        pass


app = Starlette(routes=[
    Route("/", homepage),
    Route("/chat", chat_page),
    Route("/chat.js", chat_script),
    Route("/style.css", chat_style),
    WebSocketRoute("/ws", websocket_endpoint),
])
