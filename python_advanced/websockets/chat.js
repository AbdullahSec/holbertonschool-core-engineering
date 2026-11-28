"use strict";

const status = document.querySelector("#status");
const form = document.querySelector("#message-form");
const input = document.querySelector("#message");
const button = form.querySelector("button");
const messages = document.querySelector("#messages");
const socket = new WebSocket("ws://localhost:8000/ws");

socket.addEventListener("open", () => {
  status.textContent = "Connected";
  button.disabled = false;
});

socket.addEventListener("close", () => {
  status.textContent = "Disconnected";
  button.disabled = true;
});

socket.addEventListener("message", (event) => {
  const item = document.createElement("li");
  item.textContent = event.data;
  messages.appendChild(item);
});

form.addEventListener("submit", (event) => {
  event.preventDefault();
  if (socket.readyState !== WebSocket.OPEN || !input.value) {
    return;
  }
  socket.send(input.value);
  input.value = "";
});
