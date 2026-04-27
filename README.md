# Docker Compose Demo - YZV 322E

## What is this tool?
Docker Compose is a tool for defining and running multi-container Docker applications. 
With a single YAML file, you define all services, networks, and volumes, then start 
everything with one command: `docker compose up`.

## Prerequisites
- Operating System: Linux, macOS, or Windows (with WSL2)
- Docker Engine: 20.10 or higher
- Docker Compose: v2.0 or higher (included with Docker Desktop)
- RAM: Minimum 4GB
- Disk Space: 2GB free

## Installation

Docker Compose is included with Docker Desktop. No separate installation needed.

Verify installation:
```bash
docker compose version



## Running the example
git clone https://github.com/itu-itis24-fani24/docker-compose-demo.git
cd docker-compose-demo
cp .env.example .env
docker compose up --build
curl http://localhost:5000
docker compose down