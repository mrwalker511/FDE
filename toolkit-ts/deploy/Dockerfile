# Multi-stage image for the TypeScript MCP server.
# Build from the toolkit-ts folder:  docker build -f deploy/Dockerfile -t fdekit-ts .
# Run:                               docker run --rm -p 8000:8000 fdekit-ts
# Secrets such as ANTHROPIC_API_KEY come from the runtime (docker -e or a secrets manager),
# never from this file or the image.

FROM node:26-slim AS build
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci
COPY tsconfig.json tsconfig.build.json ./
COPY src ./src
COPY examples ./examples
RUN npm run build && npm prune --omit=dev

FROM node:26-slim AS runtime
WORKDIR /app
ENV NODE_ENV=production \
    FDEKIT_MCP_TRANSPORT=http \
    HOST=0.0.0.0 \
    PORT=8000
COPY --from=build --chown=node:node /app/package.json ./
COPY --from=build --chown=node:node /app/node_modules ./node_modules
COPY --from=build --chown=node:node /app/dist ./dist
USER node
EXPOSE 8000
CMD ["node", "dist/src/mcp/main.js"]
