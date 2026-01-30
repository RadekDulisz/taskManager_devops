# TaskManager API

A simple and efficient task management REST API built with FastAPI and PostgreSQL.

## Features

- ✅ RESTful API endpoints for task management (CRUD operations)
- ✅ Health check endpoint
- ✅ PostgreSQL database with SQLAlchemy ORM
- ✅ Docker multi-stage build for optimized images
- ✅ Docker Compose for easy local development
- ✅ Comprehensive test suite with pytest
- ✅ CI/CD with GitHub Actions
- ✅ Container registry publishing (GitHub Container Registry)
- ✅ Reusable GitHub Actions workflows

## API Endpoints

### Health Check
- `GET /health` - Check API health status

### Tasks
- `GET /tasks` - Get all tasks (supports pagination with `skip` and `limit` query params)
- `GET /tasks/{id}` - Get a specific task by ID
- `POST /tasks` - Create a new task
- `PUT /tasks/{id}` - Update an existing task
- `DELETE /tasks/{id}` - Delete a task

## Quick Start

### Prerequisites
- Docker and Docker Compose
- Python 3.11+ (for local development without Docker)

### Running with Docker Compose

1. Clone the repository:
```bash
git clone https://github.com/RadekDulisz/taskmanager.git
cd taskmanager
```

2. Start the application:
```bash
docker-compose up -d
```

3. The API will be available at `http://localhost:8000`

4. Visit `http://localhost:8000/docs` for interactive API documentation (Swagger UI)

### Running Locally

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements-dev.txt
```

3. Set up PostgreSQL database and configure the `DATABASE_URL` environment variable:
```bash
cp .env.example .env
# Edit .env with your database credentials
```

**⚠️ Security Warning:** The default credentials (taskmanager/taskmanager) are for development only. 
Always use strong, unique credentials for production environments and never commit secrets to version control.

4. Run the application:
```bash
uvicorn app.main:app --reload
```

## Testing

Run the test suite:
```bash
pytest tests/ -v
```

## Development

### Project Structure
```
taskmanager/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI application
│   ├── config.py        # Configuration settings
│   ├── database.py      # Database connection
│   ├── models.py        # SQLAlchemy models
│   └── schemas.py       # Pydantic schemas
├── tests/
│   ├── __init__.py
│   ├── conftest.py      # Test configuration
│   ├── test_health.py   # Health endpoint tests
│   └── test_tasks.py    # Task endpoint tests
├── .github/
│   └── workflows/       # GitHub Actions workflows
├── Dockerfile           # Multi-stage Docker build
├── docker-compose.yml   # Docker Compose configuration
├── requirements.txt     # Production dependencies
└── requirements-dev.txt # Development dependencies
```

## CI/CD

The project uses GitHub Actions for continuous integration and deployment:

- **Pull Requests**: Runs tests and builds Docker image (does not publish)
- **Main Branch**: Runs tests, builds, and publishes Docker image to GitHub Container Registry
- **Reusable Workflows**: Test and build workflows can be reused across different pipelines

## License

MIT