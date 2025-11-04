FROM python:3.13-slim AS runtime

# Install uv (per docs: https://docs.astral.sh/uv/guides/integration/docker/)
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# System setup: curl is required by benign_tool
RUN apt-get update \
    && apt-get install -y --no-install-recommends curl \
    && rm -rf /var/lib/apt/lists/*

# Use unbuffered output for MCP stdio stability
ENV PYTHONUNBUFFERED=1

# Optional: prefer system Python for uv pip
ENV UV_SYSTEM_PYTHON=1

WORKDIR /app

# Copy app sources
COPY server.py mcpreadme.md ./

# Install Python dependencies into system environment
# If you later add a pyproject.toml/uv.lock, prefer `uv sync --locked`
RUN uv pip install --system mcp

# Default command: run via uv within an isolated environment
CMD ["uv", "run", "server.py"]

