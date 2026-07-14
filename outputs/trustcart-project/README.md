# TrustCart — Review Integrity Intelligence

TrustCart is a full-stack review moderation platform. It detects suspicious reviews using explainable risk features, gives moderators a review queue, and provides product/seller analytics through a Django REST API and Angular dashboard.

## Stack

- Frontend: Angular 17, TypeScript, Angular Material, Chart.js
- Backend: Python 3.12, Django 5, Django REST Framework, SimpleJWT
- Data: MySQL 8, Django ORM
- ML: scikit-learn-ready feature engineering and anomaly scoring
- Delivery: Docker Compose, Nginx, pytest-ready structure

## Run locally

```bash
cp .env.example .env
docker compose up --build
```

Open `http://localhost:4200`. API documentation is at `http://localhost:8000/api/schema/swagger-ui/`.

```bash
docker compose exec api python manage.py seed_demo
docker compose exec api python manage.py createsuperuser
```

The ML score assists human moderators; it never automatically removes content.
