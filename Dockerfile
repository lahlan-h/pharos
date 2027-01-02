# small python base image
FROM python:3.13-slim

# add uv, pinned version
COPY --from=ghcr.io/astral-sh/uv:0.14.0 /uv /uvx /bin/

# compiler for packages that build from source (spidev)
RUN apt-get update && apt-get install -y --no-install-recommends gcc libc6-dev network-manager \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# copy dependency files first so installs are cached
COPY pyproject.toml uv.lock ./

# install packages/libraries once
RUN uv sync --locked --no-install-project

# copy source code
COPY . .

# install the project itself, creates the entry command
RUN uv sync --locked

# run without re-checking packages
CMD ["uv", "run", "--no-sync", "entry"]