FROM node:26-bookworm-slim
ARG VERSION=dev
ENV VERSION=$VERSION
CMD ["node", "-e", "console.log('pharos test build 2', process.env.VERSION); setInterval(() => {}, 1 << 30)"]