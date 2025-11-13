"""
Docker and CI/CD Documentation for Quote of the Day.

Copyright EDUBEX, 2025
Author: AI Assistant
CreatedDate: November 13, 2025
LastModifiedDate: November 13, 2025
"""

# Docker & CI/CD Documentation

## Local Development with Docker

### Quick Start

1. **Build and run with Docker Compose**:
   ```bash
   docker-compose up --build
   ```

2. **Access the application**:
   - Web Interface: http://localhost:5000
   - API Quote: http://localhost:5000/api/quote
   - Health Check: http://localhost:5000/api/health

3. **Stop the application**:
   ```bash
   docker-compose down
   ```

### Docker Compose Features

- **Multi-stage builds**: Optimized image size (~200MB)
- **Non-root user**: Runs as `appuser` (UID: 1000) for security
- **Health checks**: Automatic container health monitoring
- **Volume mounting**: Live code changes during development
- **Network isolation**: Containers run on dedicated network

### Using Docker Compose

#### Start services
```bash
docker-compose up
```

#### Start in background
```bash
docker-compose up -d
```

#### View logs
```bash
docker-compose logs -f quote-app
```

#### Stop services
```bash
docker-compose down
```

#### Rebuild image
```bash
docker-compose up --build
```

#### Run one-off command
```bash
docker-compose run quote-app pytest tests/ -v
```

### Environment Variables

Copy `.env.example` to `.env` and customize:
```bash
cp .env.example .env
```

Available variables:
- `FLASK_ENV`: development or production
- `FLASK_DEBUG`: 1 or 0
- `FLASK_APP`: app.py (entry point)
- `PORT`: Application port (default: 5000)
- `HOST`: Bind address (default: 0.0.0.0)
- `LOG_LEVEL`: INFO, DEBUG, WARNING, ERROR

## Docker Image Details

### Dockerfile Structure

**Multi-stage build process**:

1. **Builder Stage**:
   - Base: `python:3.11-slim`
   - Installs build tools (gcc)
   - Installs Python dependencies
   - Creates wheel files for faster runtime setup

2. **Runtime Stage**:
   - Base: `python:3.11-slim`
   - Copies compiled dependencies from builder
   - Creates non-root `appuser` for security
   - Minimal final image size (~200MB)

### Image Features

- **Security**: Non-root user, minimal dependencies
- **Health Check**: Built-in health check endpoint
- **Optimization**: Multi-stage build reduces image size
- **Logging**: UTF-8 and unbuffered Python output
- **Exposed Port**: 5000 (configurable)

### Building Image Manually

```bash
# Build image
docker build -t quote-of-the-day:latest .

# Run container
docker run -p 5000:5000 quote-of-the-day:latest

# Run with environment variables
docker run -p 5000:5000 \
  -e FLASK_ENV=production \
  -e FLASK_DEBUG=0 \
  quote-of-the-day:latest
```

## CI/CD Pipeline with GitHub Actions

### Workflow Overview

The workflow file `.github/workflows/ci-cd.yml` implements:

```
┌─────────────────────┐
│  Code Push/PR       │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Lint & Test Job    │◄── Runs on all PRs and pushes
├─────────────────────┤
│ • Format (Black)    │
│ • Import Sort       │
│ • Lint (flake8)     │
│ • Type Check (mypy) │
│ • Tests (pytest)    │
│ • Coverage Report   │
└──────────┬──────────┘
           │
     ┌─────┴─────┐
     ▼           ▼
  ✗ Fail    ✓ Pass
     │           │
     │           ▼
     │    ┌──────────────────┐
     │    │ Build Image Job  │
     │    │ (No Push)        │
     │    └────────┬─────────┘
     │             │
     │             ▼
     │    ┌──────────────────────────┐
     │    │ Push to Hub Job (Main)   │◄── Only on main branch
     │    │ (Build & Push)           │
     │    └──────────────────────────┘
     │
     └─────► Stop
```

### Jobs Explained

#### 1. Lint & Test Job

Runs on every push and pull request to `main` and `develop` branches.

**Python versions tested**: 3.9, 3.10, 3.11

**Checks performed**:

- **Black (Code Formatter)**
  ```bash
  black --check --diff app tests
  ```
  Ensures code follows consistent formatting

- **isort (Import Sorter)**
  ```bash
  isort --check-only --diff app tests
  ```
  Ensures imports are properly organized

- **flake8 (Linter)**
  ```bash
  flake8 app tests --max-line-length=100 --ignore=E203,E266,E501,W503
  ```
  Detects style errors and programming mistakes

- **mypy (Type Checker)**
  ```bash
  mypy app --ignore-missing-imports --no-implicit-optional
  ```
  Validates type hints correctness

- **pytest (Tests)**
  ```bash
  pytest tests/ -v --cov=app --cov-report=xml --cov-report=term-missing
  ```
  Runs unit tests and generates coverage reports

- **Codecov (Coverage)**
  Uploads coverage reports to Codecov service

#### 2. Build Image Job

Builds Docker image (without pushing) on all pushes and PRs.

**Includes**:
- Multi-platform builds with buildx
- Dynamic metadata generation
- Image tagging (branch, SHA, version)

#### 3. Push Image Job

**Only runs when**:
- Event: Push (not PR)
- Branch: `main` (default branch)
- Previous jobs: All passed

**Includes**:
- Docker Hub authentication
- Build and push combined step
- Docker Hub description update
- Automatic image tagging

### Setting Up GitHub Actions

#### Step 1: Create Docker Hub Credentials

1. Go to Docker Hub (https://hub.docker.com)
2. Navigate to Account Settings → Security
3. Create a Personal Access Token (PAT)
4. Copy the token

#### Step 2: Add Secrets to GitHub Repository

1. Go to GitHub repository Settings
2. Navigate to Secrets and Variables → Actions
3. Create two new secrets:
   - `DOCKERHUB_USERNAME`: Your Docker Hub username
   - `DOCKERHUB_TOKEN`: Your Docker Hub PAT

#### Step 3: Verify Workflow

1. Push a commit to any branch
2. Go to Actions tab in GitHub
3. Verify "CI/CD Pipeline" workflow runs
4. Check logs for any failures

### Workflow Triggers

The workflow runs on:

```yaml
on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main, develop]
```

### Image Tagging Strategy

Docker images are tagged with:
- `branch-name`: Current branch name
- `v1.2.3`: Semantic version tags
- `v1.2`: Major.minor version
- `sha-<commit-sha>`: Full commit SHA
- `latest`: Only on main branch

### Environment Variables in CI

Available context variables:
- `REGISTRY`: docker.io
- `IMAGE_NAME`: `{username}/quote-of-the-day`
- `DOCKERHUB_USERNAME`: From secrets
- `DOCKERHUB_TOKEN`: From secrets

## Local Testing Strategy

### Test Locally Before Pushing

```bash
# Install dependencies
pip install -r requirements.txt

# Run all checks
black --check app tests
isort --check-only app tests
flake8 app tests --max-line-length=100
mypy app --ignore-missing-imports
pytest tests/ -v --cov=app
```

Or use a shell script:

```bash
#!/bin/bash
set -e

echo "Formatting with Black..."
black app tests

echo "Sorting imports..."
isort app tests

echo "Linting with flake8..."
flake8 app tests --max-line-length=100

echo "Type checking..."
mypy app --ignore-missing-imports

echo "Running tests..."
pytest tests/ -v --cov=app

echo "✓ All checks passed!"
```

### Docker Testing

```bash
# Build locally
docker build -t quote-of-the-day:test .

# Run tests in container
docker run quote-of-the-day:test pytest tests/ -v

# Run interactively
docker run -it quote-of-the-day:test bash
```

## Troubleshooting

### GitHub Actions

**Issue**: Workflow not running
- **Solution**: Check branch name matches trigger (main/develop)

**Issue**: Docker Hub push fails
- **Solution**: Verify DOCKERHUB_USERNAME and DOCKERHUB_TOKEN secrets are set

**Issue**: Tests fail in CI but pass locally
- **Solution**: Ensure Python version matches (3.9, 3.10, 3.11)

**Issue**: Coverage not uploading
- **Solution**: Verify Codecov integration is enabled

### Docker Compose

**Issue**: Port 5000 already in use
- **Solution**: Change port in docker-compose.yml or stop other services
  ```bash
  lsof -i :5000
  kill -9 <PID>
  ```

**Issue**: Container exits immediately
- **Solution**: Check logs
  ```bash
  docker-compose logs quote-app
  ```

**Issue**: File permissions error
- **Solution**: Ensure proper ownership
  ```bash
  sudo chown -R 1000:1000 .
  ```

## Best Practices

### Local Development

1. Always test locally before pushing
2. Use Docker Compose for consistency
3. Keep `.env` file local (not in git)
4. Review logs regularly

### CI/CD

1. Keep GitHub branch protection enabled
2. Require status checks to pass before merging
3. Monitor workflow runs and failures
4. Archive workflow artifacts if needed

### Docker

1. Always build before running
2. Use specific version tags, not `latest` in production
3. Scan images for vulnerabilities
4. Keep dependencies updated

### Code Quality

1. Auto-format code with Black before commit
2. Keep code coverage above 80%
3. Fix all linting warnings
4. Use meaningful commit messages

## Additional Commands

### View Docker Compose Status
```bash
docker-compose ps
```

### Scale Services
```bash
docker-compose up --scale quote-app=3
```

### Remove All Data
```bash
docker-compose down -v
```

### Remove Images
```bash
docker image rm quote-of-the-day
```

### View Image Details
```bash
docker inspect quote-of-the-day:latest
```

## References

- Docker Documentation: https://docs.docker.com/
- Docker Compose: https://docs.docker.com/compose/
- GitHub Actions: https://docs.github.com/en/actions
- Docker Best Practices: https://docs.docker.com/develop/dev-best-practices/
