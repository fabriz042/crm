# CRM

## Stack

- Frontend: Next.js, React, TypeScript, Tailwind CSS
- Backend: Django, Django REST Framework
- Database: PostgreSQL
- Infrastructure: Docker

## Requirements

- Docker and Docker Compose
- Node.js and pnpm

## Run the project

## 1. Environment variables

Use the .env.example files as reference to create .env files. In this case works with the example values.
For prod deployment, make sure to set strong passwords and secure values.

## 2. Backend

docker compose -f backend/docker-compose.yml up -d

This starts the PostgreSQL database and the Django server at http://localhost:8000/api/

## Migrations

### Create migrations
docker compose -f backend/docker-compose.yml exec crm_backend python manage.py makemigrations

### Apply migrations
docker compose -f backend/docker-compose.yml exec crm_backend python manage.py migrate

### Seed data

With the backend running, execute:

docker compose -f backend/docker-compose.yml exec crm_backend python manage.py seed

This creates 3 users, 20 companies, 1,000 clients, and 500,000 interactions

## 3. Frontend

cd frontend
pnpm run dev

The frontend will be available at http://localhost:3000

## Main view

Open http://localhost:3000 in your browser


## Troubleshooting
- If you encounter issues with backend after making migrations, try restarting the docker containers.
- Ensure that the ports 8000 (backend) and 3000 (frontend) are not being used by other applications.