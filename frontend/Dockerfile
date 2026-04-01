# ── Stage 1 : Build React ────────────────────────────────────────
FROM node:22-alpine AS builder
# Node 22 LTS — compatible avec Ubuntu 24.04 ecosystem

WORKDIR /app

# Copier package.json en premier pour optimiser le cache Docker
COPY package*.json ./
RUN npm ci --silent --prefer-offline

COPY . .

# Variables d'environnement de build
ARG REACT_APP_API_URL=/api
ARG REACT_APP_ENV=production
ENV REACT_APP_API_URL=$REACT_APP_API_URL
ENV REACT_APP_ENV=$REACT_APP_ENV

RUN npm run build

# ── Stage 2 : Nginx Alpine ──────────────────────────────────────
FROM nginx:1.27-alpine
# nginx 1.27 stable — recommandé avec Ubuntu 24.04

COPY --from=builder /app/build /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80

HEALTHCHECK --interval=30s --timeout=5s --retries=3 \
  CMD wget -qO- http://localhost/healthz || exit 1

CMD ["nginx", "-g", "daemon off;"]
