# Python React Application

Full-stack web application with Django backend, React frontend, PostgreSQL database, and Nginx reverse proxy. All services run in Docker containers with hot-reload enabled for development.

## Tech Stack

- **Backend**: Django 5.2 + Django REST Framework
- **Frontend**: React with TypeScript, CRACO
- **Database**: PostgreSQL 16
- **Web Server**: Nginx (reverse proxy)
- **Containerization**: Docker + Docker Compose

## Architecture

```
Client → Nginx (Port 80) → Backend (Port 8000)
                         → Frontend (Port 3000 - dev only)

Backend ↔ PostgreSQL (Port 5432, isolated network)
```

### Network Isolation

- **backend_network**: PostgreSQL ↔ Backend (isolated from external access)
- **frontend_network**: Nginx ↔ Backend, Frontend (public-facing)

## Project Structure

```
python_react_app/
├── backend/                 # Django application
│   ├── apps/
│   │   └── submissions/     # Main app (models, views, services, repositories)
│   ├── config/              # Django settings, urls, wsgi/asgi
│   ├── health/              # Health check endpoint
│   ├── tests/               # pytest tests (unit, integration, api)
│   │   ├── unit/
│   │   ├── integration/
│   │   └── api/
│   ├── Dockerfile
│   ├── entrypoint.sh
│   ├── requirements.txt
│   └── requirements-dev.txt
├── frontend/               # React TypeScript application
│   ├── src/
│   │   ├── api/            # API client (Axios)
│   │   ├── components/     # Reusable UI components
│   │   ├── pages/          # Page components (Home, Submission, History)
│   │   ├── features/       # Feature-specific logic
│   │   ├── hooks/          # Custom React hooks
│   │   ├── types/          # TypeScript type definitions
│   │   ├── utils/          # Utility functions
│   │   └── styles/         # Global styles
│   ├── Dockerfile
│   └── craco.config.js
├── nginx/                  # Reverse proxy configuration
│   ├── Dockerfile
│   └── nginx.conf
├── docker-compose.yml
├── .env.example
├── Makefile
└── README.md
```

## Prerequisites

- Docker 20.10+
- Docker Compose 2.0+

## Quick Start

### 1. Clone and Setup Environment

```bash
# Copy environment template
cp .env.example .env

# Edit .env and set secure values
nano .env
```

**Required changes in .env:**
- `POSTGRES_PASSWORD` - Set a strong password
- `DJANGO_SECRET_KEY` - Generate a random secret key
- `DJANGO_ALLOWED_HOSTS` - Add your domain if deploying

### 2. Build and Start Services

```bash
# Build all Docker images
make build

# Start all services
make up

# Check status
make ps
```

### 3. Access the Application

- **Frontend (via Nginx)**: http://localhost
- **Frontend (direct dev server)**: http://localhost:3000
- **Backend API**: http://localhost/api/
- **Admin Panel**: http://localhost/admin/ (after creating superuser)

### 4. Create Admin User

```bash
make createsuperuser
```

## API Endpoints

- `POST /api/submit` - Submit form data (`{date, first_name, last_name}`)
- `GET /api/history` - Get submission history
- `GET /health/` - Backend health check

## Available Commands

```bash
make help              # Show all available commands
make build             # Build Docker images
make up                # Start services
make down              # Stop services
make restart           # Restart all services
make logs              # View logs from all services
make logs-backend      # View backend logs only
make logs-nginx        # View nginx logs only
make logs-postgres     # View postgres logs only
make clean             # Stop and remove containers & volumes
make rebuild           # Rebuild from scratch (no cache)
make migrate           # Run database migrations
make makemigrations    # Create new migrations
make shell             # Open Django shell
make createsuperuser   # Create Django admin user
make ps                # Show running containers
make health            # Check service health status
make exec-backend      # Open bash in backend container
make exec-nginx        # Open shell in nginx container
make exec-postgres     # Open PostgreSQL CLI
```

### Testing Commands

```bash
make test              # Run all tests
make test-unit         # Run unit tests only
make test-integration  # Run integration tests only
make test-api          # Run API tests only
make test-coverage     # Run tests with coverage report
make test-fast         # Run tests in parallel
```

## Service Configuration

### Health Checks

All services include health checks:

- **PostgreSQL**: `pg_isready` check every 10s
- **Backend**: HTTP check on `/health/` endpoint every 30s
- **Nginx**: HTTP check on `/nginx-health` endpoint every 30s

### Restart Policies

- **PostgreSQL**: `unless-stopped`
- **Backend**: `on-failure:3`
- **Nginx**: `unless-stopped`

### Security Features

#### Docker Security

- Non-root users in all containers
- Network isolation between services
- Read-only volume mounts where possible

#### Nginx Security

- Security headers (X-Frame-Options, X-Content-Type-Options, X-XSS-Protection)
- Rate limiting (10 req/s for API, 2 req/s for submit)
- Gzip compression enabled
- Static file caching (1 year for immutable assets)

### Volumes

- `postgres_data`: Database persistence
- `static_files`: Django static files
- `media_files`: User-uploaded files
- `frontend_build`: React production build

## Development

### Hot Reload

Both backend and frontend support hot-reload in development:

- **Backend**: Django runserver with source code mounted (`./backend:/app`)
- **Frontend**: React dev server with polling enabled (`WATCHPACK_POLLING`, `CHOKIDAR_USEPOLLING`)

Code changes are reflected automatically without rebuilding containers.

### Backend Development

```bash
make shell             # Access Django shell
make migrate           # Run migrations
make makemigrations    # Create migrations after model changes
make test              # Run tests
make exec-backend      # Access backend container
```

### Frontend Development

```bash
# Frontend runs automatically with hot-reload on port 3000
# To restart:
docker-compose restart frontend
```

### Database Access

```bash
make exec-postgres
# Or manually:
docker-compose exec postgres psql -U app_user -d app_db
```

## Environment Variables

Required in `.env` (copy from `.env.example`):

| Variable | Description | Default |
|---|---|---|
| `POSTGRES_DB` | Database name | `app_db` |
| `POSTGRES_USER` | Database user | `app_user` |
| `POSTGRES_PASSWORD` | Database password | `change_me_in_production` |
| `DB_HOST` | Database host | `postgres` |
| `DB_PORT` | Database port | `5432` |
| `DJANGO_SECRET_KEY` | Django secret key | (must change) |
| `DJANGO_DEBUG` | Debug mode | `True` |
| `DJANGO_ALLOWED_HOSTS` | Allowed hosts | `localhost,127.0.0.1` |
| `APP_ENV` | Environment | `development` |

## Troubleshooting

### Services won't start

```bash
make logs
make logs-backend
make health
```

### Database connection errors

```bash
docker-compose ps postgres
docker-compose exec backend nc -zv postgres 5432
```

### Nginx 502 errors

```bash
docker-compose ps backend
curl http://localhost/api/
```

### Frontend not updating

```bash
docker-compose logs frontend | grep -i polling
docker-compose restart frontend
```

### Reset everything

```bash
make clean
make rebuild
```

## Production Deployment

Before deploying:

1. Set strong `POSTGRES_PASSWORD` in `.env`
2. Generate secure `DJANGO_SECRET_KEY`
3. Set `DJANGO_DEBUG=False`
4. Set `APP_ENV=production`
5. Update `DJANGO_ALLOWED_HOSTS` with your domain
6. Add SSL/TLS termination to Nginx
7. Set up database backups
8. Configure monitoring and logging