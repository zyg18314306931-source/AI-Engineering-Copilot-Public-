#!/usr/bin/env sh

curl -X POST "http://127.0.0.1:8000/v1/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "List practical checks before using a surrogate model in an engineering workflow.",
    "system_prompt": "You are a careful engineering assistant. Use concise bullet points."
  }'
