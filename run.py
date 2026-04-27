"""
run.py — Entry point for the FlaskShop application.

Usage:
    python run.py

The app runs in debug mode by default. Set DEBUG=0 in environment to disable.
"""

import os
from app import create_app

app = create_app()

if __name__ == "__main__":
    debug = os.environ.get("DEBUG", "1") != "0"
    app.run(debug=debug, host="0.0.0.0", port=5000)
