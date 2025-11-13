"""
Routes blueprint for Quote of the Day application.

Copyright EDUBEX, 2025
Author: AI Assistant
CreatedDate: November 13, 2025
LastModifiedDate: November 13, 2025
"""

from flask import Blueprint, render_template, jsonify
from datetime import datetime
from app.quotes import QuoteService

# Create blueprint
main_bp = Blueprint("main", __name__)

# Initialize quote service
quote_service = QuoteService("quotes.json")


@main_bp.route("/", methods=["GET"])
def index():
    """
    Serve the main page with today's quote.

    Returns:
        Rendered HTML template with today's quote.
    """
    quote_data = quote_service.get_quote_for_date()
    return render_template(
        "quote.html",
        quote=quote_data["quote"],
        date=quote_data["date"],
    )


@main_bp.route("/api/quote", methods=["GET"])
def api_quote():
    """
    Get today's quote in JSON format.

    Returns:
        JSON object with quote and date.
    """
    quote_data = quote_service.get_quote_for_date()
    return jsonify(quote_data)


@main_bp.route("/api/health", methods=["GET"])
def api_health():
    """
    Health check endpoint.

    Returns:
        JSON object with status.
    """
    return jsonify({"status": "healthy"})
