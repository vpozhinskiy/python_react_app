.PHONY: help build up down restart logs clean migrate shell createsuperuser test test-unit test-integration test-api test-all test-coverage test-fast ps health

help:
	@echo "Available commands:"
	@echo "  make build           - Build all Docker images"
	@echo "  make up              - Start all services"
	@echo "  make down            - Stop all services"
	@echo "  make restart         - Restart all services"
	@echo "  make logs            - Show logs from all services"
	@echo "  make clean           - Stop and remove all containers, volumes"
	@echo "  make migrate         - Run Django migrations"
	@echo "  make shell           - Open Django shell"
	@echo "  make createsuperuser - Create Django superuser"
	@echo "  make test            - Run all tests (alias for test-all)"
	@echo "  make test-unit       - Run unit tests only"
	@echo "  make test-integration- Run integration tests only"
	@echo "  make test-api        - Run API tests only"
	@echo "  make test-all        - Run all tests"
	@echo "  make test-coverage   - Run all tests with coverage report"
	@echo "  make test-fast       - Run tests in parallel"
	@echo "  make ps              - Show running containers"
	@echo "  make health          - Check health status of all services"

build:
	docker-compose build

up:
	docker-compose up

down:
	docker-compose down

restart:
	docker-compose restart

logs:
	docker-compose logs -f

logs-backend:
	docker-compose logs -f backend

logs-nginx:
	docker-compose logs -f nginx

logs-postgres:
	docker-compose logs -f postgres

clean:
	docker-compose down -v
	docker system prune -f

migrate:
	docker-compose exec backend python manage.py migrate

makemigrations:
	docker-compose exec backend python manage.py makemigrations

shell:
	docker-compose exec backend python manage.py shell

createsuperuser:
	docker-compose exec backend python manage.py createsuperuser

# Testing commands
test-unit:
	docker-compose exec -T backend pytest tests/unit -m unit -v

test-integration:
	docker-compose exec -T backend pytest tests/integration -m integration -v

test-api:
	docker-compose exec -T backend pytest tests/api -m api -v

test-all:
	docker-compose exec -T backend pytest tests -v

test:
	docker-compose exec -T backend pytest tests -v

test-coverage:
	docker-compose exec -T backend pytest --cov --cov-report=html --cov-report=term

test-fast:
	docker-compose exec -T backend pytest -n auto tests

ps:
	docker-compose ps

health:
	@echo "Checking health status..."
	@docker-compose ps
	@echo ""
	@echo "Backend health:"
	@curl -f http://localhost/api/ || echo "Backend not responding"
	@echo ""
	@echo "Nginx health:"
	@curl -f http://localhost/nginx-health || echo "Nginx not responding"

rebuild:
	docker-compose down
	docker-compose build --no-cache
	docker-compose up

exec-backend:
	docker-compose exec backend /bin/bash

exec-nginx:
	docker-compose exec nginx /bin/sh

exec-postgres:
	docker-compose exec postgres psql -U $(POSTGRES_USER) -d $(POSTGRES_DB)
