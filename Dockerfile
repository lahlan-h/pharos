FROM node:26-bookworm-slim
WORKDIR /pharos

RUN apt-get update \
&& apt-get install -y --no-install-recommends mbpoll \
&& rm -rf /var/lib/apt/lists/*

COPY . .
RUN npm ci

ARG VERSION=dev
ENV VERSION=$VERSION

ENV VERSION=$VERSION
CMD ["node_modules/.bin/tsx", "packages/entrypoint/src/index.ts"]