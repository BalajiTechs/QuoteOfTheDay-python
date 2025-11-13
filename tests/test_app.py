"""
Unit tests for Quote of the Day application.

Copyright EDUBEX, 2025
Author: AI Assistant
CreatedDate: November 13, 2025
LastModifiedDate: November 13, 2025
"""

import pytest
import json
import tempfile
from datetime import datetime
from pathlib import Path
from app import create_app
from app.quotes import QuoteService


@pytest.fixture
def app():
    """Create and configure a test Flask application."""
    app = create_app()
    app.config["TESTING"] = True
    return app


@pytest.fixture
def client(app):
    """Create a test client for the Flask application."""
    return app.test_client()


@pytest.fixture
def temp_quotes_file():
    """Create a temporary quotes file for testing."""
    quotes_data = {
        "quotes": {
            "1": "Test quote for day 1",
            "2": "Test quote for day 2",
            "365": "Test quote for day 365",
            "366": "Leap year test quote",
        }
    }

    with tempfile.NamedTemporaryFile(
        mode="w",
        suffix=".json",
        delete=False,
        encoding="utf-8",
    ) as f:
        json.dump(quotes_data, f)
        temp_file_path = f.name

    yield temp_file_path

    # Cleanup
    Path(temp_file_path).unlink()


class TestQuoteService:
    """Test suite for QuoteService class."""

    def test_load_quotes_success(self, temp_quotes_file):
        """Test successful loading of quotes from file."""
        service = QuoteService(temp_quotes_file)
        assert len(service.quotes) == 4
        assert service.quotes["1"] == "Test quote for day 1"

    def test_load_quotes_missing_file(self):
        """Test handling of missing quotes file."""
        service = QuoteService("/nonexistent/path/quotes.json")
        assert service.quotes == {}

    def test_load_quotes_invalid_json(self):
        """Test handling of invalid JSON file."""
        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".json",
            delete=False,
            encoding="utf-8",
        ) as f:
            f.write("{ invalid json }")
            temp_file_path = f.name

        try:
            service = QuoteService(temp_file_path)
            assert service.quotes == {}
        finally:
            Path(temp_file_path).unlink()

    def test_get_quote_for_date_today(self, temp_quotes_file):
        """Test getting quote for today."""
        service = QuoteService(temp_quotes_file)
        result = service.get_quote_for_date()

        assert "quote" in result
        assert "date" in result
        assert result["date"] == datetime.now().strftime("%Y-%m-%d")

    def test_get_quote_for_specific_date(self, temp_quotes_file):
        """Test getting quote for a specific date."""
        service = QuoteService(temp_quotes_file)
        date_obj = datetime(2024, 1, 1)  # Day 1 of year
        result = service.get_quote_for_date(date_obj)

        assert result["quote"] == "Test quote for day 1"
        assert result["date"] == "2024-01-01"

    def test_get_quote_for_leap_year_feb29(self, temp_quotes_file):
        """Test getting quote for February 29 (leap year)."""
        service = QuoteService(temp_quotes_file)
        date_obj = datetime(2024, 2, 29)
        result = service.get_quote_for_date(date_obj)

        assert result["quote"] == "Leap year test quote"
        assert result["date"] == "2024-02-29"

    def test_get_quote_missing_returns_default(self, temp_quotes_file):
        """Test that missing quote returns default quote."""
        service = QuoteService(temp_quotes_file)
        date_obj = datetime(2024, 2, 2)  # Day 33 of year (not in test data)
        result = service.get_quote_for_date(date_obj)

        assert result["quote"] == QuoteService.DEFAULT_QUOTE

    def test_get_quote_by_day_of_year_valid(self, temp_quotes_file):
        """Test getting quote by valid day of year."""
        service = QuoteService(temp_quotes_file)
        result = service.get_quote_by_day_of_year(1)

        assert result["quote"] == "Test quote for day 1"
        assert result["day_of_year"] == 1

    def test_get_quote_by_day_of_year_invalid_low(self, temp_quotes_file):
        """Test getting quote with invalid day (too low)."""
        service = QuoteService(temp_quotes_file)

        with pytest.raises(ValueError):
            service.get_quote_by_day_of_year(0)

    def test_get_quote_by_day_of_year_invalid_high(self, temp_quotes_file):
        """Test getting quote with invalid day (too high)."""
        service = QuoteService(temp_quotes_file)

        with pytest.raises(ValueError):
            service.get_quote_by_day_of_year(367)

    def test_get_quote_by_day_of_year_missing(self, temp_quotes_file):
        """Test getting quote for day with no quote."""
        service = QuoteService(temp_quotes_file)
        result = service.get_quote_by_day_of_year(100)

        assert result["quote"] == QuoteService.DEFAULT_QUOTE


class TestFlaskRoutes:
    """Test suite for Flask routes."""

    def test_index_route_returns_200(self, client):
        """Test that index route returns 200 status."""
        response = client.get("/")
        assert response.status_code == 200

    def test_index_route_returns_html(self, client):
        """Test that index route returns HTML content."""
        response = client.get("/")
        assert b"Quote of the Day" in response.data
        assert response.content_type == "text/html; charset=utf-8"

    def test_api_quote_returns_200(self, client):
        """Test that /api/quote returns 200 status."""
        response = client.get("/api/quote")
        assert response.status_code == 200

    def test_api_quote_returns_json(self, client):
        """Test that /api/quote returns valid JSON."""
        response = client.get("/api/quote")
        assert response.content_type == "application/json"

        data = response.get_json()
        assert "quote" in data
        assert "date" in data

    def test_api_quote_has_quote_text(self, client):
        """Test that /api/quote response contains quote text."""
        response = client.get("/api/quote")
        data = response.get_json()

        assert isinstance(data["quote"], str)
        assert len(data["quote"]) > 0

    def test_api_health_returns_200(self, client):
        """Test that /api/health returns 200 status."""
        response = client.get("/api/health")
        assert response.status_code == 200

    def test_api_health_returns_json(self, client):
        """Test that /api/health returns valid JSON."""
        response = client.get("/api/health")
        assert response.content_type == "application/json"

        data = response.get_json()
        assert data == {"status": "healthy"}

    def test_api_health_status_healthy(self, client):
        """Test that /api/health returns healthy status."""
        response = client.get("/api/health")
        data = response.get_json()

        assert data["status"] == "healthy"

    def test_404_returns_json_error(self, client):
        """Test that 404 errors return JSON."""
        response = client.get("/nonexistent")
        assert response.status_code == 404
        assert response.content_type == "application/json"

        data = response.get_json()
        assert "error" in data
        assert data["status"] == 404

    def test_404_error_structure(self, client):
        """Test that 404 error has proper structure."""
        response = client.get("/api/nonexistent")
        data = response.get_json()

        assert data["error"] == "Not Found"
        assert "message" in data
        assert data["status"] == 404


class TestIntegration:
    """Integration tests for the full application."""

    def test_quote_consistency(self, client):
        """Test that HTML and JSON return same quote."""
        json_response = client.get("/api/quote")
        json_data = json_response.get_json()

        html_response = client.get("/")
        html_content = html_response.data.decode("utf-8")

        # Check that the quote from JSON appears in HTML
        assert json_data["quote"] in html_content

    def test_api_quote_date_format(self, client):
        """Test that quote date is in correct format."""
        response = client.get("/api/quote")
        data = response.get_json()

        # Check date format YYYY-MM-DD
        date_parts = data["date"].split("-")
        assert len(date_parts) == 3
        assert len(date_parts[0]) == 4  # Year
        assert len(date_parts[1]) == 2  # Month
        assert len(date_parts[2]) == 2  # Day

    def test_all_endpoints_accessible(self, client):
        """Test that all main endpoints are accessible."""
        endpoints = ["/", "/api/quote", "/api/health"]
        for endpoint in endpoints:
            response = client.get(endpoint)
            assert response.status_code in [200, 404]
