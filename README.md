# Lab 1: First ML Product - Movie Rating Prediction API

## Overview

Build your first ML product - a Movie Rating Prediction API using collaborative filtering, REST API, and Docker containerization.

## Project Structure

```
ddm501-lab1-starter/
├── app/
│   ├── __init__.py
│   ├── main.py           # FastAPI application (TODO)
│   ├── model.py          # ML model loading & prediction (TODO)
│   ├── schemas.py        # Pydantic models (TODO)
│   └── config.py         # Configuration
├── models/               # Saved ML models
├── tests/
│   ├── __init__.py
│   └── test_api.py       # Unit tests (TODO)
├── scripts/
│   └── train_model.py    # Model training script
├── Dockerfile            # (TODO)
├── docker-compose.yml    # (TODO)
├── requirements.txt
└── README.md
```

## Prerequisites

- Python 3.10 (the pinned deps `scikit-surprise==1.1.3` / `numpy==1.26.2` do **not** build on Python 3.11+)
- Docker & Docker Compose
- Git

> **Recommended: use Docker.** The image is built on `python:3.10-slim`, so training,
> testing, and running all work out of the box without a local Python 3.10 setup.
> See [Run with Docker](#5-run-with-docker) below.

## Quick Start

### 1. Clone and Setup

```bash
unzip ddm501-lab1-starter.zip
cd ddm501-lab1-starter

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt
```

### 2. Train the Model

```bash
python scripts/train_model.py
```

This will download MovieLens 100K dataset and train an SVD model.

### 3. Run the API

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 4. Test the API

```bash
# Health check
curl http://localhost:8000/health

# Predict
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{"user_id": "196", "movie_id": "242"}'
```

### 5. Run with Docker

The Docker image runs Python 3.10 internally, so you don't need a local Python 3.10
environment. All three steps below can be done through the image:

```bash
# Build the image
docker build -t ddm501-lab1 .

# Train the model into ./models (persisted via the mounted volume)
docker run --rm -v "$PWD/models:/app/models" ddm501-lab1 python scripts/train_model.py

# Run the test suite
docker run --rm -v "$PWD/models:/app/models" ddm501-lab1 pytest tests/ -v

# Start the API (detached) — reads the model from ./models
docker compose up -d

# Verify it's healthy, then tear down
curl http://localhost:8000/health
docker compose down
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API info |
| GET | `/health` | Health check (status + model_loaded) |
| GET | `/model/info` | Model version / type / loaded state |
| POST | `/predict` | Get a single rating prediction |
| POST | `/predict/batch` | Get predictions for multiple pairs |
| GET | `/docs` | Swagger documentation |

### Example: `POST /predict`

Request:

```json
{ "user_id": "196", "movie_id": "242" }
```

Response:

```json
{ "user_id": "196", "movie_id": "242", "predicted_rating": 3.87, "model_version": "1.0.0" }
```

## Completed Tasks

- [x] `app/model.py` - `_load_model()`, `predict()`, `predict_batch()`
- [x] `app/schemas.py` - Pydantic request/response models
- [x] `app/main.py` - `/predict` + `/predict/batch` with error handling
- [x] `Dockerfile` - health check + curl
- [x] `docker-compose.yml` - service, volume, env, restart policy
- [x] `tests/test_api.py` - happy-path, edge-case, and batch tests

## Running Tests

```bash
# Inside Docker (recommended — no local Python 3.10 needed)
docker run --rm -v "$PWD/models:/app/models" ddm501-lab1 pytest tests/ -v

# Or locally, if you have a Python 3.10 venv with requirements installed
pytest tests/ -v

# With coverage
pytest tests/ -v --cov=app --cov-report=html
```

## Grading Rubric

| Criteria | Weight |
|----------|--------|
| Working ML Model | 25% |
| REST API | 25% |
| Docker Setup | 20% |
| Test Cases | 20% |
| Documentation | 10% |

## Submission

1. Complete all TODO tasks
2. Ensure all tests pass
3. Push to your GitHub repository
4. Submit the repository link
