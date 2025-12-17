# Multi-stage build for frontend and backend
FROM node:18-alpine AS frontend-builder

WORKDIR /app/frontend

# Copy frontend package files
COPY frontend/package*.json ./
RUN npm ci

# Copy frontend source code
COPY frontend/ ./

# Build the frontend
RUN npm run build

# Backend stage
FROM python:3.10-slim

RUN apt update && apt install -y socat supervisor gcc libgmp3-dev

RUN mkdir -p /app
WORKDIR /app

# Copy the application code
COPY challenge/application/ ./application/
COPY flag.txt /flag.txt

# Copy built frontend from previous stage
COPY --from=frontend-builder /app/frontend/out ./static/

# Install Python dependencies
WORKDIR /app/application
RUN pip3 install -r requirements.txt

EXPOSE 1337

ENV PORT=1337
ENV PYTHONDONTWRITEBYTECODE=1

ENTRYPOINT ["python3", "/app/application/app.py"]
