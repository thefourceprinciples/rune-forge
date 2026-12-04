FROM python:3.11-slim
WORKDIR /app
COPY . .
CMD ["python", "rune_forge_mcp.py"]
