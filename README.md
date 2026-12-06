# MLOps CI/CD Pipeline – Feature Hashing Prediction Service

A small prediction service used to demonstrate an end-to-end **MLOps CI/CD pipeline**:
every push is linted, unit-tested, packaged as a **Docker** image, started as a container
and verified with a smoke test, all automatically with **GitHub Actions**.

## What the service does

A **Flask** API applies the *hashing trick*, a common feature-engineering technique for
high-cardinality categorical features (e.g. city names in ad-click prediction): each value is
mapped to one of a fixed number of buckets with a deterministic hash.

| Method | Endpoint   | Body                    | Response                                  |
|--------|------------|-------------------------|-------------------------------------------|
| GET    | `/health`  | –                       | `{"status": "healthy"}`                   |
| POST   | `/predict` | `{"city": "Istanbul"}`  | `{"city": "Istanbul", "bucket": 691}`     |

## CI/CD Pipeline (`.github/workflows/main.yml`)

1. **Lint** – Pylint, build fails below a score of 7.0
2. **Unit tests** – pytest (`tests/test_feature.py`)
3. **Build** – Docker image
4. **Deploy** – run the container
5. **Smoke test** – call `/health` on the running container (`tests/smoke_test.py`)

## Run locally

```bash
pip install -r requirements.txt
pytest tests/test_feature.py

docker build -t mlops-homework .
docker run -p 5000:5000 mlops-homework
curl -X POST localhost:5000/predict -H "Content-Type: application/json" -d '{"city": "Istanbul"}'
```

## Tech Stack

Python · Flask · pytest · Pylint · Docker · GitHub Actions
