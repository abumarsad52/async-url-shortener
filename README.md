# 🔗 Async URL Shortener API

A high-performance, asynchronous URL shortener service built with FastAPI, PostgreSQL, Redis, and Celery.

## ✨ Features

- 🚀 **Fast & Async**: Built with FastAPI for high-performance async operations
- 💾 **PostgreSQL**: Reliable database storage with SQLAlchemy ORM
- ⚡ **Redis Caching**: Fast URL lookups with Redis caching layer
- 📊 **Analytics**: Background click tracking with Celery
- 🐳 **Docker**: Easy deployment with Docker Compose
- 🔄 **Auto-reload**: Development mode with hot-reloading
- ✅ **Error Handling**: Comprehensive error handling and logging

## 🛠️ Tech Stack

- **FastAPI** - Modern async web framework
- **PostgreSQL** - Primary database
- **Redis** - Caching and message broker
- **Celery** - Background task processing
- **SQLAlchemy** - ORM with async support
- **Alembic** - Database migrations
- **Uvicorn** - ASGI server

## 📋 Prerequisites

- Docker and Docker Compose installed
- (Optional) Python 3.11+ if running locally

## 🚀 Quick Start

### Using Docker Compose (Recommended)

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd url_shortener
   ```

2. **Start all services**
   ```bash
   docker compose up -d
   ```

3. **Run database migrations**
   ```bash
   docker compose exec web alembic upgrade head
   ```

4. **Access the API**
   - API: http://localhost:8001
   - API Documentation: http://localhost:8001/docs
   - Alternative Docs: http://localhost:8001/redoc

## 📡 API Endpoints

### `POST /shorten`
Create a shortened URL.

**Request:**
```json
{
  "original_url": "https://example.com/very/long/url"
}
```

**Response:**
```json
{
  "id": 1,
  "short_code": "aB3xY9",
  "original_url": "https://example.com/very/long/url",
  "created_at": "2025-11-06T05:52:12.502627Z",
  "click_count": 0
}
```

### `GET /r/{short_code}`
Redirect to the original URL.

**Example:**
```
GET http://localhost:8001/r/aB3xY9
```

Returns a `307 Temporary Redirect` to the original URL.

### `GET /`
Health check endpoint.

**Response:**
```json
{
  "message": "Welcome to the Async URL Shortener API"
}
```

## 🏗️ Project Structure

```
url_shortener/
├── alembic/              # Database migrations
│   ├── versions/         # Migration files
│   └── env.py            # Alembic configuration
├── app/
│   ├── api/
│   │   └── routes/
│   │       └── shortener.py  # API endpoints
│   ├── core/
│   │   └── config.py     # Application settings
│   ├── crud/
│   │   └── url.py        # Database operations
│   ├── db/
│   │   ├── base.py       # Base model class
│   │   └── session.py    # Database session
│   ├── models/
│   │   └── url.py        # URL model
│   ├── schemas/
│   │   └── url.py        # Pydantic schemas
│   ├── services/
│   │   ├── cache.py      # Redis caching
│   │   └── shortcode.py  # Short code generation
│   ├── tasks/
│   │   └── analytics.py  # Celery tasks
│   └── main.py           # FastAPI application
├── docker-compose.yml     # Docker services
├── Dockerfile            # Container image
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## 🔧 Configuration

### Environment Variables

The application uses environment variables for configuration. You can set them in `docker-compose.yml` or create a `.env` file:

```env
DATABASE_URL=postgresql+asyncpg://postgres:postgres@db:5432/url_db
REDIS_URL=redis://redis:6379/0
BASE_URL=http://localhost:8001
SHORT_CODE_LENGTH=6
```

### Docker Services

- **web**: FastAPI application (port 8001)
- **db**: PostgreSQL database (port 5432)
- **redis**: Redis cache (port 6379)
- **worker**: Celery worker for background tasks

## 📊 Database Migrations

### Create a new migration
```bash
docker compose exec web alembic revision --autogenerate -m "description"
```

### Apply migrations
```bash
docker compose exec web alembic upgrade head
```

### Rollback migration
```bash
docker compose exec web alembic downgrade -1
```

## 🧪 Testing the API

### Using cURL

**Create a shortened URL:**
```bash
curl -X POST "http://localhost:8001/shorten" \
  -H "Content-Type: application/json" \
  -d '{"original_url": "https://example.com"}'
```

**Access shortened URL:**
```bash
curl -L "http://localhost:8001/r/YOUR_SHORT_CODE"
```

### Using the Interactive Docs

Visit http://localhost:8001/docs for interactive API documentation where you can test endpoints directly.

## 🔍 Monitoring & Logs

### View logs
```bash
docker compose logs -f
```

### View specific service logs
```bash
docker compose logs -f web
docker compose logs -f worker
```

### Database shell
```bash
docker compose exec db psql -U postgres -d url_db
```

## 🛠️ Development

### Local Development (without Docker)

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up environment variables**
   ```bash
   export DATABASE_URL="postgresql+asyncpg://postgres:postgres@localhost:5432/url_db"
   export REDIS_URL="redis://localhost:6379/0"
   ```

3. **Run migrations**
   ```bash
   alembic upgrade head
   ```

4. **Start the server**
   ```bash
   uvicorn app.main:app --reload
   ```

5. **Start Celery worker** (in another terminal)
   ```bash
   celery -A app.tasks.analytics.celery_app worker --loglevel=info
   ```

## 🐛 Troubleshooting

### Database connection errors
- Ensure PostgreSQL container is running: `docker compose ps`
- Check database credentials in `docker-compose.yml`
- Verify DATABASE_URL format: `postgresql+asyncpg://user:password@host:port/dbname`

### Redis connection errors
- Redis connection failures are handled gracefully - the app will work without Redis, but caching will be disabled
- Check Redis container: `docker compose ps redis`

### Migration errors
- Ensure database is running before running migrations
- Check if table already exists: `docker compose exec db psql -U postgres -d url_db -c "\dt"`

### Port conflicts
- Change ports in `docker-compose.yml` if 8001, 5432, or 6379 are already in use

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📞 Support

For issues and questions, please open an issue on the repository.

---

**Built with ❤️ using FastAPI**

