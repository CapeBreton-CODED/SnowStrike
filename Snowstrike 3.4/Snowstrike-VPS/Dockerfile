FROM node:24-bookworm-slim
WORKDIR /app
COPY --chown=node:node index.js sqlite.mjs serve.mjs package.json ./
COPY --chown=node:node *.sql ./
ENV BIND=0.0.0.0 PORT=8818 PLAYER_DB=/data/Snowstrike.sqlite NODE_ENV=production
EXPOSE 8818
USER node
CMD ["node", "serve.mjs"]
