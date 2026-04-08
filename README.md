# Data Pipeline

A simple **data pipeline** using Docker:

- **Flask API** – Mock server serving customer JSON data.
- **FastAPI** – Fetches data from Flask and inserts/updates PostgreSQL.
- **PostgreSQL** – Stores customer data.

## Architecture

Flask → FastAPI → PostgreSQL → API Response

---

## Endpoints

### Flask API (Port 5000)

- `GET /api/health` – Health check
- `GET /api/customers?page=1&limit=5` – Paginated customers
- `GET /api/customers/<id>` – Single customer by ID

### FastAPI (Port 8000)

- `POST /api/ingest` – Fetch and upsert all customers
- `GET /api/customers?page=1&limit=5` – Paginated customers
- `GET /api/customers/<id>` – Single customer by ID

---

## Setup

### Prerequisites

- Docker
- Docker Compose
- Python 3

### Run Locally

```bash
docker compose build --no-cache
docker compose up -d
```

### Stopping containers

```bash
docker-compose down
```
