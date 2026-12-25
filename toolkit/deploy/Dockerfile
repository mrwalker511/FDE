# Multi-stage image for the MCP server (or any fdekit service).
# Build from the toolkit folder:  docker build -f deploy/Dockerfile -t fdekit .
# Run:                            docker run --rm -p 8000:8000 fdekit
# Secrets such as ANTHROPIC_API_KEY come from the runtime (docker -e or a secrets manager),
# never from this file or the image.

FROM python:3.13-slim AS build
RUN pip install --no-cache-dir "uv>=0.11,<0.12"
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy UV_PYTHON_DOWNLOADS=never
WORKDIR /app
COPY pyproject.toml uv.lock README.md ./
RUN uv sync --frozen --no-dev --no-install-project
COPY src ./src
RUN uv sync --frozen --no-dev

FROM python:3.13-slim AS runtime
RUN useradd --create-home --uid 10001 app
WORKDIR /app
COPY --from=build --chown=app:app /app /app
ENV PATH="/app/.venv/bin:$PATH" \
    PYTHONUNBUFFERED=1 \
    FDEKIT_MCP_TRANSPORT=streamable-http \
    HOST=0.0.0.0 \
    PORT=8000
USER app
EXPOSE 8000
CMD ["fdekit-mcp"]
