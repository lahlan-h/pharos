FROM python:3.13-slim

COPY --from=ghcr.io/astral-sh/uv:0.14.0 /uv /uvx /bin/

WORKDIR /app

COPY . .

# Install packages/libraries once
RUN uv sync --locked

CMD ["uv", "run", "--no-sync", "entry"]