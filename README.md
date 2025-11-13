# Quote of the Day

A production-ready Flask application that serves daily inspirational quotes with support for HTTP and JSON APIs.

## Features

- **Web Interface**: Display today's quote on a beautiful HTML page (`/`)
- **JSON API**: Get today's quote in JSON format (`/api/quote`)
- **Health Check**: Monitor application status (`/api/health`)
- **365 Unique Quotes**: One quote for each day of the year
- **Leap Year Support**: Special handling for February 29
- **Error Handling**: Proper JSON error responses for invalid requests
- **Production-Ready**: Type hints, comprehensive tests, and clean code

## Project Structure

```
QuoteOfTheDay-python/
├── app.py                    # Flask app factory and error handlers
├── app/
│   ├── __init__.py          # Package initialization
│   ├── quotes.py            # QuoteService class for quote management
│   └── routes.py            # Blueprint with all route handlers
├── templates/
│   └── quote.html           # Jinja2 HTML template
├── tests/
│   ├── __init__.py
│   └── test_app.py          # Comprehensive pytest test suite
├── .github/
│   └── workflows/
│       └── ci-cd.yml        # GitHub Actions CI/CD pipeline
├── quotes.json              # 365 unique quotes + leap year quote
├── requirements.txt         # Python dependencies
├── Dockerfile               # Multi-stage Docker image
├── docker-compose.yml       # Docker Compose for local development
├── .env.example             # Example environment variables
├── .flake8                  # Flake8 linter configuration
├── pyproject.toml           # Black, isort, mypy, pytest configuration
├── README.md                # This file
├── QUICKSTART.md            # Quick reference guide
├── DOCKER_CI_CD.md          # Docker and CI/CD documentation
└── TEST_SUMMARY.md          # Test verification report
```

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/BalajiTechs/QuoteOfTheDay-python.git
   cd QuoteOfTheDay-python
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Docker Setup

### Quick Start with Docker Compose

```bash
docker-compose up --build
```

Access at http://localhost:5000

See [DOCKER_CI_CD.md](DOCKER_CI_CD.md) for detailed Docker documentation.

## Usage

### Running the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

### API Endpoints

#### 1. Get Quote (HTML Page)
```
GET /
```
Returns an HTML page displaying today's quote with a beautiful UI.

**Example Response**: HTML page with styled quote display

#### 2. Get Quote (JSON)
```
GET /api/quote
```
Returns today's quote in JSON format.

**Example Response**:
```json
{
  "quote": "The only way to do great work is to love what you do. - Steve Jobs",
  "date": "2025-11-13"
}
```

#### 3. Health Check
```
GET /api/health
```
Simple health check endpoint.

**Example Response**:
```json
{
  "status": "healthy"
}
```

## Error Handling

### 404 Not Found
```json
{
  "error": "Not Found",
  "message": "The requested resource was not found.",
  "status": 404
}
```

### 500 Internal Server Error
```json
{
  "error": "Internal Server Error",
  "message": "An unexpected error occurred.",
  "status": 500
}
```

## Features in Detail

### Quote Management
- **365 unique quotes**: One for each day of the year (days 1-365)
- **Leap year handling**: Special quote for February 29 (day 366)
- **Fallback quote**: "Keep going, you are doing great!" if quote is missing
- **Graceful error handling**: Works even with missing or corrupted quote files

### Code Quality
- **Type hints**: Full type annotations throughout
- **Docstrings**: Comprehensive docstrings for all functions and classes
- **Error handling**: Proper exception handling and validation
- **Code organization**: Modular structure with clear separation of concerns

## Testing

### Run All Tests
```bash
pytest tests/ -v
```

### Run Tests with Coverage
```bash
pytest tests/ -v --cov=app --cov-report=html
```

### Code Quality Checks

**Format code with Black**:
```bash
black app tests
```

**Sort imports**:
```bash
isort app tests
```

**Lint code**:
```bash
flake8 app tests --max-line-length=100
```

**Type checking**:
```bash
mypy app --ignore-missing-imports
```

### Run All Checks
```bash
black --check app tests && \
isort --check-only app tests && \
flake8 app tests --max-line-length=100 && \
mypy app --ignore-missing-imports && \
pytest tests/ -v --cov=app
```

### Test Coverage

The test suite includes:
- **QuoteService Tests**: Quote loading, retrieval, and error handling
- **Route Tests**: All endpoints return correct status codes and formats
- **Integration Tests**: Full application workflow validation

## CI/CD Pipeline

### GitHub Actions Workflow

The project includes a comprehensive CI/CD pipeline (`.github/workflows/ci-cd.yml`) that:

1. **Lint & Test** (on all PRs and pushes):
   - Code formatting check (Black)
   - Import sorting (isort)
   - Linting (flake8)
   - Type checking (mypy)
   - Unit tests with coverage
   - Multiple Python versions (3.9, 3.10, 3.11)

2. **Build Docker Image** (on all PRs and pushes):
   - Multi-platform Docker builds
   - Dynamic metadata generation
   - Image tagging (branch, commit SHA, version)

3. **Push to Docker Hub** (on merge to main only):
   - Automatic Docker image push
   - Hub description update
   - Only if previous jobs pass

### Docker Hub Integration

Push Docker images to Docker Hub automatically on main branch merges.

**Setup required**:
1. Add GitHub Secrets:
   - `DOCKERHUB_USERNAME`: Your Docker Hub username
   - `DOCKERHUB_TOKEN`: Your Docker Hub Personal Access Token

See [DOCKER_CI_CD.md](DOCKER_CI_CD.md) for complete setup instructions.

## Code Headers

All source files include the required copyright header:
```python
"""
Module description.

Copyright EDUBEX, 2025
Author: AI Assistant
CreatedDate: November 13, 2025
LastModifiedDate: November 13, 2025
"""
```

## Dependencies

### Runtime
- **Flask 3.0.0**: Web framework

### Development & Testing
- **pytest 7.4.3**: Testing framework
- **pytest-cov 4.1.0**: Code coverage reporting
- **python-dotenv 1.0.0**: Environment variable management

### Code Quality
- **flake8 6.1.0**: Style linter
- **black 23.12.0**: Code formatter
- **isort 5.13.2**: Import sorter
- **mypy 1.7.1**: Static type checker

All dependencies are listed in `requirements.txt` and `pyproject.toml`.

## File Organization

### Core Application Files

**app.py**
- Flask app factory function `create_app()`
- Global error handlers for 404 and 500 errors
- Entry point for running the application

**app/quotes.py**
- `QuoteService` class for managing quote data
- Methods for retrieving quotes by date or day of year
- Graceful handling of missing data

**app/routes.py**
- Blueprint containing all route handlers
- Quote service initialization
- Three main routes: `/`, `/api/quote`, `/api/health`

**templates/quote.html**
- Beautiful, responsive HTML template
- Jinja2 template variables for dynamic content
- Modern CSS styling with gradient background

### Data Files

**quotes.json**
- Dictionary with 366 entries (days 1-365 + leap year)
- Each quote includes attribution
- Valid JSON format for easy parsing

### Test Files

**tests/test_app.py**
- 30+ comprehensive test cases
- Fixtures for Flask app, client, and test data
- Tests for QuoteService, routes, error handling, and integration

## Development

### Code Style
- PEP 8 compliant
- Type hints for all functions
- Comprehensive docstrings
- Clean, readable code

### Adding New Features
1. Create new methods in `QuoteService` if data-related
2. Add routes in `app/routes.py` if API-related
3. Update tests in `tests/test_app.py`
4. Follow the existing code style and structure

## License

Copyright EDUBEX, 2025

## Author

AI Assistant
