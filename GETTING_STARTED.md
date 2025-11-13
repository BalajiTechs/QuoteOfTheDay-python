"""
Getting Started Guide for Quote of the Day Development.

Copyright EDUBEX, 2025
Author: AI Assistant
CreatedDate: November 13, 2025
LastModifiedDate: November 13, 2025
"""

# Getting Started Guide

## Table of Contents

1. [First Time Setup](#first-time-setup)
2. [Local Development](#local-development)
3. [Testing Your Code](#testing-your-code)
4. [Code Quality](#code-quality)
5. [Docker Development](#docker-development)
6. [Making a Pull Request](#making-a-pull-request)
7. [Common Tasks](#common-tasks)

## First Time Setup

### 1. Clone the Repository

```bash
git clone https://github.com/BalajiTechs/QuoteOfTheDay-python.git
cd QuoteOfTheDay-python
```

### 2. Create Virtual Environment

```bash
# Create venv
python -m venv venv

# Activate venv
source venv/bin/activate          # macOS/Linux
# or
venv\Scripts\activate              # Windows
```

### 3. Install Dependencies

```bash
# Install all (including dev tools)
make dev

# Or manually
pip install -r requirements.txt
pip install pytest pytest-cov flake8 black isort mypy
```

### 4. Verify Installation

```bash
# Run tests
make test

# Check linting
make lint
```

## Local Development

### Running the Application

```bash
# Using make
make run

# Or directly
python app.py
```

Access at: http://localhost:5000

### Project Structure Quick Reference

```
app.py                      # Main app entry point
app/
  ├── quotes.py            # Quote service logic
  └── routes.py            # API routes
templates/
  └── quote.html           # HTML template
tests/
  └── test_app.py          # Test suite
quotes.json                # Quote data
```

### Modifying Code

1. **Add a new route**:
   - Edit `app/routes.py`
   - Add test in `tests/test_app.py`

2. **Modify quote logic**:
   - Edit `app/quotes.py`
   - Update `QuoteService` class
   - Add/update tests

3. **Change HTML template**:
   - Edit `templates/quote.html`
   - Test in browser at http://localhost:5000

## Testing Your Code

### Run All Tests

```bash
make test
# or
pytest tests/ -v
```

### Run Specific Test

```bash
pytest tests/test_app.py::TestFlaskRoutes::test_index_route_returns_200 -v
```

### Run with Coverage

```bash
make coverage
# Shows coverage report in terminal + generates htmlcov/index.html
```

### Test-Driven Development

```bash
# Watch mode (requires pytest-watch)
pip install pytest-watch
ptw tests/ -v
```

## Code Quality

### Auto-Format Code

```bash
make format
# Formats with Black and sorts imports with isort
```

### Check Code Quality

```bash
# Run all checks
make lint

# Or individually:
flake8 app tests                                        # Linting
black --check app tests                                 # Format check
isort --check-only app tests                            # Import check
mypy app --ignore-missing-imports                       # Type check
```

### Pre-Commit Workflow

```bash
# Before committing, run:
make pre-commit

# This runs: format → lint → test
```

### Fix Common Issues

**Black formatting issues**:
```bash
black app tests
```

**Import sorting issues**:
```bash
isort app tests
```

**Type errors**:
```bash
mypy app --ignore-missing-imports
```

## Docker Development

### Quick Start with Docker Compose

```bash
# Build and start
make docker-up

# View logs
make docker-logs

# Stop
make docker-down
```

Or using docker-compose directly:

```bash
docker-compose up --build
```

### Test in Container

```bash
# Run tests inside container
docker-compose run quote-app pytest tests/ -v

# Open shell in container
docker-compose run quote-app bash
```

### Build Docker Image

```bash
make docker-build
# or
docker build -t quote-of-the-day:latest .
```

### Run Local Image

```bash
docker run -p 5000:5000 quote-of-the-day:latest
```

## Making a Pull Request

### Workflow

1. **Create feature branch**:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make changes** (test as you go):
   ```bash
   # Edit files
   make pre-commit    # Format and test
   ```

3. **Commit changes**:
   ```bash
   git add .
   git commit -m "feat: add your feature description"
   ```

4. **Push to GitHub**:
   ```bash
   git push origin feature/your-feature-name
   ```

5. **Create PR on GitHub**

6. **Wait for CI to pass**:
   - GitHub Actions will run linting and tests
   - All checks must pass before merge
   - Docker image will be built but not pushed

7. **Address review comments** (if any)

8. **Merge to main**:
   - On merge to main, Docker image is pushed to Docker Hub
   - CI/CD pipeline completes

### Commit Message Convention

```
type: description

# Types: feat, fix, docs, style, refactor, perf, test, chore

Examples:
feat: add leap year quote support
fix: handle missing quotes file gracefully
docs: update README with Docker instructions
test: add integration tests for health check
```

## Common Tasks

### Add a New Quote

1. Edit `quotes.json`
2. Find the day number (1-365, or 366 for Feb 29)
3. Update or add the quote
4. Test by running the app

### Change Default Quote

Edit `app/quotes.py`:
```python
class QuoteService:
    DEFAULT_QUOTE = "Your new default quote here!"
```

### Add New API Endpoint

1. **Add route in `app/routes.py`**:
   ```python
   @main_bp.route("/api/new-endpoint", methods=["GET"])
   def new_endpoint():
       return jsonify({"message": "Hello"})
   ```

2. **Add test in `tests/test_app.py`**:
   ```python
   def test_new_endpoint(client):
       response = client.get("/api/new-endpoint")
       assert response.status_code == 200
   ```

3. **Run tests**:
   ```bash
   make test
   ```

### Update Dependencies

1. Edit `requirements.txt`
2. Test locally:
   ```bash
   pip install -r requirements.txt
   make test
   ```
3. Commit changes

### Set Up GitHub Secrets (for CI/CD)

For Docker Hub push to work, add these secrets to your GitHub repository:

**Settings → Secrets and Variables → Actions**

1. `DOCKERHUB_USERNAME`: Your Docker Hub username
2. `DOCKERHUB_TOKEN`: Your Docker Hub Personal Access Token

### Monitor CI/CD Pipeline

1. Push to any branch → "CI/CD Pipeline" workflow runs
2. View in GitHub: **Actions** tab
3. On main branch merge → Image pushed to Docker Hub
4. Check Docker Hub repository for new images

## Useful Commands Reference

### Make Commands

```bash
make help            # Show all available commands
make install         # Install production dependencies
make dev             # Install with dev tools
make run             # Run Flask app
make test            # Run tests
make coverage        # Run tests with coverage
make lint            # Run all linters
make format          # Auto-format code
make docker-up       # Start Docker Compose
make docker-down     # Stop Docker Compose
make clean           # Clean cache files
make pre-commit      # Run all checks before commit
```

### Git Commands

```bash
git status                          # Check status
git branch                          # List branches
git checkout -b feature/name        # Create feature branch
git add .                           # Stage changes
git commit -m "message"             # Commit
git push origin branch-name         # Push to GitHub
git pull origin main                # Pull latest main
```

### Docker Commands

```bash
docker build -t quote-of-the-day .              # Build image
docker run -p 5000:5000 quote-of-the-day       # Run container
docker ps                                       # List running containers
docker logs container-id                        # View logs
docker-compose up                               # Start services
docker-compose down                             # Stop services
```

### Python Commands

```bash
python -m venv venv                 # Create virtual environment
source venv/bin/activate            # Activate venv
pip install -r requirements.txt     # Install dependencies
python app.py                       # Run app
pytest tests/                       # Run tests
black app tests                     # Format code
flake8 app tests                    # Lint code
mypy app                            # Type check
```

## Troubleshooting

### Port 5000 Already in Use

```bash
# Find process using port 5000
lsof -i :5000

# Kill process
kill -9 <PID>
```

### Virtual Environment Issues

```bash
# Deactivate current venv
deactivate

# Remove and recreate
rm -rf venv
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Docker Issues

```bash
# Clean up everything
docker-compose down -v
docker system prune -a

# Rebuild
docker-compose up --build
```

### Test Failures

```bash
# Run with verbose output
pytest tests/ -vv

# Run specific test
pytest tests/test_app.py::TestQuoteService::test_get_quote_for_date_today -vv

# Stop on first failure
pytest tests/ -x
```

### Import Errors

```bash
# Ensure you're in the project root
cd QuoteOfTheDay-python

# Make sure venv is activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

## Need Help?

1. Check existing issues on GitHub
2. Review documentation:
   - [README.md](README.md) - Project overview
   - [QUICKSTART.md](QUICKSTART.md) - Quick reference
   - [DOCKER_CI_CD.md](DOCKER_CI_CD.md) - Docker & CI/CD
3. Run `make help` for command reference

## Resources

- Flask Documentation: https://flask.palletsprojects.com/
- pytest Documentation: https://docs.pytest.org/
- Docker Documentation: https://docs.docker.com/
- GitHub Actions: https://docs.github.com/en/actions

---

Happy coding! 🚀
