"""
Quick start guide for Quote of the Day application.

Copyright EDUBEX, 2025
Author: AI Assistant
CreatedDate: November 13, 2025
LastModifiedDate: November 13, 2025
"""

# QUICK START GUIDE

## 1. Install Dependencies
```bash
pip install -r requirements.txt
```

## 2. Run the Application
```bash
python app.py
```

The app will be available at: http://localhost:5000

## 3. Test the Application
```bash
pytest tests/test_app.py -v
```

## 4. API Endpoints

### Get Today's Quote (HTML)
```
GET http://localhost:5000/
```

### Get Today's Quote (JSON)
```
GET http://localhost:5000/api/quote
```

Response:
```json
{
  "quote": "The only way to do great work is to love what you do. - Steve Jobs",
  "date": "2025-11-13"
}
```

### Health Check
```
GET http://localhost:5000/api/health
```

Response:
```json
{
  "status": "healthy"
}
```

## 5. Key Features

✓ 365 unique quotes (1 per day)
✓ Leap year support (Feb 29)
✓ Beautiful HTML interface
✓ JSON API endpoints
✓ Comprehensive error handling
✓ Type hints and docstrings
✓ 30+ unit tests
✓ Production-ready code

## 6. Project Structure

- `app.py` - Main Flask application
- `app/quotes.py` - Quote service (loads and manages quotes)
- `app/routes.py` - API routes
- `templates/quote.html` - HTML template
- `quotes.json` - All 365 quotes
- `tests/test_app.py` - Unit tests
- `requirements.txt` - Dependencies

## 7. Common Commands

### Run with custom port
```bash
python -c "from app import create_app; app = create_app(); app.run(port=8000)"
```

### Run tests with coverage
```bash
pytest tests/ --cov=app --cov-report=html
```

### Check code quality
```bash
python -m flake8 app tests
```

## 8. Customization

### Add new quote for specific date
Edit `quotes.json` and update the day number. For example, to update day 1:
```json
{
  "quotes": {
    "1": "Your custom quote here",
    ...
  }
}
```

### Change application port
Edit `app.py` and modify the port in the last line:
```python
app.run(debug=True, host="0.0.0.0", port=5000)  # Change 5000 to your port
```

## 9. Troubleshooting

### ModuleNotFoundError: No module named 'flask'
Solution: Run `pip install -r requirements.txt`

### Template not found error
Solution: Make sure you're running `app.py` from the project root directory

### Port already in use
Solution: Change the port or kill the process using the port:
```bash
lsof -i :5000
kill -9 <PID>
```

## 10. Development

All code follows these standards:
- PEP 8 style guide
- Type hints throughout
- Comprehensive docstrings
- Error handling with try/except
- Modular, testable code

Happy quoting! ✨
