"""
Configuration Module

Loads API credentials from the .env file.
"""

import os
from pathlib import Path

try:
    from dotenv import load_dotenv
except ImportError:
    def load_dotenv(dotenv_path=None):
        dotenv_path = Path(dotenv_path or Path(__file__).resolve().parents[1] / ".env")
        if not dotenv_path.exists():
            return False

        with dotenv_path.open("r", encoding="utf-8") as env_file:
            for line in env_file:
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, value = line.split("=", 1)
                key = key.strip()
                value = value.strip().strip('"\'')
                if key and key not in os.environ:
                    os.environ[key] = value
        return True

load_dotenv()


API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")
BASE_URL = os.getenv("BASE_URL")


if not API_KEY:
    raise ValueError("API_KEY not found in .env")

if not API_SECRET:
    raise ValueError("API_SECRET not found in .env")

if not BASE_URL:
    raise ValueError("BASE_URL not found in .env")