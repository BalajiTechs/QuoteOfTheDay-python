#!/usr/bin/env python3
"""
Quick validation script to test the application.
"""

import sys
import json
from datetime import datetime
from pathlib import Path

# Add the project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

try:
    print("Testing imports...")
    
    # Test importing app.py module
    print("  - Importing app.create_app...")
    from app import create_app
    print("    ✓ Successfully imported create_app from app")
    
    # Test importing QuoteService
    print("  - Importing app.quotes.QuoteService...")
    from app.quotes import QuoteService
    print("    ✓ Successfully imported QuoteService")
    
    # Test creating Flask app
    print("\nTesting Flask app creation...")
    flask_app = create_app()
    print("  ✓ Flask app created successfully")
    
    # Test QuoteService
    print("\nTesting QuoteService...")
    service = QuoteService("quotes.json")
    print(f"  ✓ QuoteService initialized with {len(service.quotes)} quotes")
    
    # Test getting quote
    print("\nTesting quote retrieval...")
    quote_data = service.get_quote_for_date()
    print(f"  ✓ Today's quote: {quote_data['quote'][:50]}...")
    print(f"  ✓ Date: {quote_data['date']}")
    
    # Test Flask routes
    print("\nTesting Flask routes...")
    with flask_app.test_client() as client:
        # Test index
        print("  - Testing GET /")
        response = client.get("/")
        assert response.status_code == 200
        print(f"    ✓ Index route: {response.status_code}")
        
        # Test API quote
        print("  - Testing GET /api/quote")
        response = client.get("/api/quote")
        assert response.status_code == 200
        data = response.get_json()
        assert "quote" in data
        assert "date" in data
        print(f"    ✓ Quote API: {response.status_code}")
        print(f"      Quote: {data['quote'][:50]}...")
        print(f"      Date: {data['date']}")
        
        # Test health
        print("  - Testing GET /api/health")
        response = client.get("/api/health")
        assert response.status_code == 200
        data = response.get_json()
        assert data == {"status": "healthy"}
        print(f"    ✓ Health check: {response.status_code}")
        print(f"      Status: {data['status']}")
    
    print("\n" + "="*50)
    print("✓ ALL VALIDATION TESTS PASSED!")
    print("="*50)
    
except Exception as e:
    print(f"\n✗ ERROR: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
