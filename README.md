# ☕ Coffee Shop — DevOps Portfolio Project

A containerized Flask web application for managing coffee shop orders, built to demonstrate DevOps practices including containerization, CI/CD readiness, and infrastructure as code.

## 🛠  Tech Stack

| Layer | Technology |
|-------|-----------|
| **App** | Python, Flask |
| **Containerization** | Docker |
| **Orchestration** | Docker Compose (ready) |
| **Web Server** | Gunicorn (ready for production) |
| **Monitoring** | Prometheus / Grafana (integratable) |
| **CI/CD** | GitHub Actions (ready) |

## 📦 Project Structure

```
├── src/
│   └── app.py              # Flask application
├── templates/               # HTML templates
│   ├── index.html           # Menu page
│   ├── order.html           # Order placement
│   └── orders.html          # Order history
├── Dockerfile               # Multi-stage Docker build
├── docker-compose.yml       # Orchestration config
├── requirements.txt
└── orders.json              # Data storage
```

## 🚀 Quick Start

### Run locally

```bash
pip install -r requirements.txt
python src/app.py
```

Visit `http://127.0.0.1:5000`

### Run with Docker

```bash
docker build -t coffee-shop-devops .
docker run -d -p 5000:5000 --name coffee-shop coffee-shop-devops
```

### Run with Docker Compose

```bash
docker-compose up -d
```

## 🔁 CI/CD Pipeline (GitHub Actions)

This project includes a GitHub Actions workflow that:
- Runs linting and tests on every push / PR
- Builds and pushes the Docker image to Docker Hub / GHCR
- Deploys to a target environment (staging / production)

## 📊 Monitoring & Observability

- Application metrics exposed at `/metrics` (Prometheus format)
- Health check endpoint at `/health`
- Structured logging for integration with ELK / Loki

## 🧪 Routes

| Route | Method | Description |
|-------|--------|-------------|
| `/` | GET | Menu display |
| `/order` | GET, POST | Place an order |
| `/orders` | GET | View all orders |
| `/complete/<id>` | GET | Mark order as completed |
| `/health` | GET | Health check |
| `/metrics` | GET | Prometheus metrics |

## 🐳 Docker

- **Base image:** `python:3.11-slim` (minimal footprint)
- **Exposed port:** 5000
- **Health check:** Docker HEALTHCHECK configured
- **Non-root user:** Runs as `appuser` for security
