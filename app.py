"""
Main Flask application for Quote of the Day service.

Copyright EDUBEX, 2025
Author: AI Assistant
CreatedDate: November 13, 2025
LastModifiedDate: November 13, 2025
"""

from flask import Flask, jsonify
from typing import Tuple


def create_app() -> Flask:
    """
    Create and configure the Flask application.

    Returns:
        Configured Flask application instance.
    """
    app = Flask(__name__)
    app.config["JSON_SORT_KEYS"] = False

    # Register error handlers
    @app.errorhandler(404)
    def not_found(error: Exception) -> Tuple[dict, int]:
        """Handle 404 Not Found errors."""
        return (
            jsonify({
                "error": "Not Found",
                "message": "The requested resource was not found.",
                "status": 404,
            }),
            404,
        )

    @app.errorhandler(500)
    def internal_error(error: Exception) -> Tuple[dict, int]:
        """Handle 500 Internal Server errors."""
        return (
            jsonify({
                "error": "Internal Server Error",
                "message": "An unexpected error occurred.",
                "status": 500,
            }),
            500,
        )

    # Import and register blueprints
    from app.routes import main_bp

    app.register_blueprint(main_bp)

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, host="0.0.0.0", port=5000)
