FROM python:3.12-slim
WORKDIR /app
COPY rune_lexicon.py rune_forge_mcp.py mcp.json ./
ENTRYPOINT ["python3", "rune_forge_mcp.py"]
