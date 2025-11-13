"""
Quote service module for managing quote retrieval by date.

Copyright EDUBEX, 2025
Author: AI Assistant
CreatedDate: November 13, 2025
LastModifiedDate: November 13, 2025
"""

import json
from datetime import datetime
from pathlib import Path
from typing import Dict, Optional


class QuoteService:
    """Service for managing and retrieving quotes based on date."""

    DEFAULT_QUOTE = "Keep going, you are doing great!"
    LEAP_YEAR_QUOTE = "Every four years, you get an extra day. Make it count!"

    def __init__(self, quotes_file: str = "quotes.json") -> None:
        """
        Initialize the QuoteService with a quotes file.

        Args:
            quotes_file: Path to the JSON file containing quotes.
        """
        self.quotes_file = quotes_file
        self.quotes: Dict[str, str] = {}
        self._load_quotes()

    def _load_quotes(self) -> None:
        """
        Load quotes from the JSON file.

        Handles missing or empty files gracefully.
        """
        try:
            file_path = Path(self.quotes_file)
            if not file_path.exists():
                self.quotes = {}
                return

            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                self.quotes = data.get("quotes", {})
        except (json.JSONDecodeError, IOError):
            self.quotes = {}

    def get_quote_for_date(
        self, date_obj: Optional[datetime] = None
    ) -> Dict[str, str]:
        """
        Get the quote for a specific date.

        Args:
            date_obj: datetime object. If None, uses today's date.

        Returns:
            Dictionary with 'quote' and 'date' keys.
        """
        if date_obj is None:
            date_obj = datetime.now()

        # Handle leap year (Feb 29)
        if date_obj.month == 2 and date_obj.day == 29:
            quote = self.quotes.get("366", self.LEAP_YEAR_QUOTE)
        else:
            # Calculate day of year (1-365)
            day_of_year = date_obj.timetuple().tm_yday
            quote = self.quotes.get(
                str(day_of_year), self.DEFAULT_QUOTE
            )

        return {
            "quote": quote,
            "date": date_obj.strftime("%Y-%m-%d"),
        }

    def get_quote_by_day_of_year(self, day_of_year: int) -> Dict[str, str]:
        """
        Get the quote for a specific day of year (1-366).

        Args:
            day_of_year: Day of year (1-366).

        Returns:
            Dictionary with 'quote' and 'day_of_year' keys.

        Raises:
            ValueError: If day_of_year is invalid.
        """
        if not (1 <= day_of_year <= 366):
            raise ValueError("day_of_year must be between 1 and 366")

        quote = self.quotes.get(str(day_of_year), self.DEFAULT_QUOTE)

        return {
            "quote": quote,
            "day_of_year": day_of_year,
        }
