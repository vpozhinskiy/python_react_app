# Python React Application

Full-stack web application with Django backend, React frontend, PostgreSQL database, and Nginx reverse proxy.

## Tech Stack

- **Backend**: Django 5.2 + Django REST Framework
- **Frontend**: React
- **Database**: PostgreSQL 16
- **Web Server**: Nginx
- **Containerization**: Docker + Docker Compose

## Architecture

```
Client → Nginx (Reverse Proxy) → Django Backend
                                → React Frontend

Backend ← → PostgreSQL Database
```

### Network Isolation

- **backend_network**: PostgreSQL ↔ Backend (isolated from external access)
- **frontend_network**: Nginx ↔ Backend (public-facing)

## Project Structure

```
python_react_app/
├── backend/                 # Django application
│   ├── Dockerfile          # Multi-stage build with non-root user
│   ├── entrypoint.sh       # Database initialization & migrations
│   ├── requirements.txt    # Python dependencies
│   └── .dockerignore
├── frontend/               # React application
│   ├── Dockerfile          # Build-only container
│   └── .dockerignore
├── nginx/                  # Reverse proxy configuration
│   ├── Dockerfile
│   └── nginx.conf          # Security headers, rate limiting, gzip
├── docker-compose.yml      # Service orchestration
├── .env.example            # Environment variables template
├── .gitignore
├── Makefile               # Convenience commands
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

- **Frontend**: http://localhost
- **Backend API**: http://localhost/api/
- **Admin Panel**: http://localhost/admin/ (after creating superuser)

### 4. Create Admin User

```bash
make createsuperuser
```

## Available Commands

```bash
make help              # Show all available commands
make build             # Build Docker images
make up                # Start services in background
make down              # Stop services
make restart           # Restart all services
make logs              # View logs from all services
make logs-backend      # View backend logs only
make logs-nginx        # View nginx logs only
make clean             # Stop and remove containers & volumes
make migrate           # Run database migrations
make makemigrations    # Create new migrations
make shell             # Open Django shell
make createsuperuser   # Create Django admin user
make test              # Run backend tests
make ps                # Show running containers
make health            # Check service health status
make rebuild           # Rebuild from scratch (no cache)
make exec-backend      # Open bash in backend container
make exec-nginx        # Open shell in nginx container
make exec-postgres     # Open PostgreSQL CLI
```

## Service Configuration

### Health Checks

All services include health checks:

- **PostgreSQL**: `pg_isready` check every 10s
- **Backend**: HTTP check on `/health/` endpoint every 30s
- **Nginx**: HTTP check on `/nginx-health` endpoint every 30s

### Restart Policies

- **PostgreSQL**: `unless-stopped` (always restart except manual stop)
- **Backend**: `on-failure:3` (restart up to 3 times on failure)
- **Nginx**: `unless-stopped`

### Security Features

#### Docker Security

- Multi-stage builds to minimize image size
- Non-root users in all containers
- Read-only volume mounts where possible
- Network isolation between services

#### Nginx Security

- Security headers (X-Frame-Options, X-Content-Type-Options, X-XSS-Protection)
- Rate limiting (10 req/s for API, 2 req/s for submit)
- Gzip compression enabled
- Static file caching (1 year for immutable assets)

### Volumes

- `postgres_data`: Database persistence
- `static_files`: Django static files (CSS, JS, admin)
- `media_files`: User-uploaded files
- `frontend_build`: React production build

## Development

### Backend Development

```bash
# Access Django shell
make shell

# Run migrations
make migrate

# Create migrations after model changes
make makemigrations

# Run tests
make test

# Access backend container
make exec-backend
```

### Frontend Development

Frontend is built during container startup. To rebuild:

```bash
docker-compose restart frontend nginx
```

### Database Access

```bash
# PostgreSQL CLI
make exec-postgres

# Or manually
docker-compose exec postgres psql -U app_user -d app_db
```

## Troubleshooting

### Services won't start

```bash
# Check logs
make logs

# Check specific service
make logs-backend
make logs-nginx
make logs-postgres

# Check health status
make health
```

### Database connection errors

```bash
# Verify PostgreSQL is healthy
docker-compose ps postgres

# Check backend can reach database
docker-compose exec backend nc -zv postgres 5432
```

### Nginx 502 errors

```bash
# Check backend is running
docker-compose ps backend

# Check backend health
curl http://localhost/api/
```

### Reset everything

```bash
# Stop and remove all containers, volumes, networks
make clean

# Rebuild from scratch
make rebuild
```

## Production Deployment

### Before deploying:

1. Set strong `POSTGRES_PASSWORD` in `.env`
2. Generate secure `DJANGO_SECRET_KEY`
3. Set `DJANGO_DEBUG=False`
4. Update `DJANGO_ALLOWED_HOSTS` with your domain
5. Consider adding SSL/TLS termination to Nginx
6. Set up regular database backups
7. Configure proper monitoring and logging

### Recommended additions for production:

- SSL certificates (Let's Encrypt)
- Database backup automation
- Container registry for images
- Secrets management (Docker secrets, Vault)
- Monitoring (Prometheus, Grafana)
- Log aggregation

## Next Steps

- **Stage 2**: Implement Django backend (API endpoints, models, views)
- **Stage 3**: Implement React frontend (pages, forms, routing)

## License

[Your License Here]
