# Kasparro ETL Backend

## Overview

This project implements a **Dockerized ETL backend system** that ingests data from **multiple data sources**, transforms and normalizes them into a unified schema, stores the results in **PostgreSQL**, and exposes the processed data through authenticated REST APIs built using **FastAPI**.

The system is designed to:

- Start automatically via Docker
- Execute the ETL pipeline on container startup
- Resume ingestion incrementally using checkpoints
- Expose API endpoints immediately for querying and monitoring

---

## Technology Stack

- **Language:** Python 3.11  
- **Web Framework:** FastAPI  
- **ORM:** SQLAlchemy 2.x  
- **Database:** PostgreSQL 15  
- **Containerization:** Docker, Docker Compose  
- **Testing:** unittest (containerized execution)  
- **Observability:** Prometheus-compatible metrics  

---

## High-Level Architecture
CSV Sources (Standard + Quirky)
↓
ETL Runner
↓
PostgreSQL Database
↓
FastAPI API Layer


The system consists of two Docker-managed services:

1. **PostgreSQL Database**
2. **Application Service (ETL + API)**

---

## ETL Design

The ETL pipeline is implemented inside the `ingestion` module and follows a deterministic **Extract–Transform–Load** workflow with incremental ingestion and recovery guarantees.

### Extract
- Data is ingested from:
  - `data/source.csv` (standard CSV)
  - `data/source_quirky.csv` (schema-mismatched CSV)

### Transform
- Records from all sources are normalized into a **unified schema**
- Field mapping and type validation are applied
- Schema mismatches are handled gracefully

### Load
- Raw records are stored in raw tables
- Normalized records are stored in a unified table
- A **checkpoint table** tracks ingestion progress per source
- An **ETL run table** records success/failure metadata

### Incremental & Recovery Logic
- Previously ingested records are never reprocessed
- Checkpoints ensure resume-on-failure behavior
- Failures are recorded and surfaced via the `/stats` endpoint

The ETL pipeline runs **automatically when the application container starts**.

---

## Database Design

The PostgreSQL schema includes:

- **Raw Records Table**  
  Stores original ingested data.

- **Unified Records Table**  
  Stores normalized records exposed through the API.

- **Checkpoint Table**  
  Tracks last processed cursor per data source.

- **ETL Run Table**  
  Stores metadata for each ETL execution:
  - Status
  - Records processed
  - Start & finish timestamps
  - Error messages (if any)

SQLAlchemy is used as the ORM, and all tables are created automatically at runtime.

---

## API Design

All API endpoints are protected using an API key passed via request headers (`x-api-key`).

| Endpoint | Description |
|--------|------------|
| `GET /health` | Application & database health check |
| `GET /data` | Paginated access to normalized records |
| `GET /stats` | ETL summary statistics |
| `GET /metrics` | Prometheus-compatible metrics |

### Example Request

```bash
curl http://localhost:8000/data \
  -H "x-api-key: test"

## Run

### Start the Application

From the project root directory, run:

```bash

docker compose up --build

docker compose run --rm app \
  python -m unittest discover -s tests -p "test_*.py"

## Test

All tests are executed **inside the Docker environment** to ensure consistency with the
production runtime.

### Run Test Suite

From the project root directory, run:

```bash
docker compose run --rm app python -m unittest discover -s tests -p "test_*.py"

