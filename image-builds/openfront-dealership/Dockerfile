FROM node:22-bookworm-slim AS deps
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci

FROM node:22-bookworm-slim AS build
WORKDIR /app
ENV NEXT_TELEMETRY_DISABLED=1
COPY --from=deps /app/node_modules ./node_modules
COPY . .
RUN npm run build

FROM node:22-bookworm-slim AS runtime
WORKDIR /app
ENV NODE_ENV=production PORT=3000 NEXT_TELEMETRY_DISABLED=1
COPY --from=build /app /app
# Prisma CLI is a devDependency but npm run migrate executes it at runtime.
# Retain the locked dependencies until upstream separates migration tooling.
RUN test -x node_modules/.bin/prisma
EXPOSE 3000
CMD ["sh", "-ec", "npm run migrate && exec npm start"]
