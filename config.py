from os import getenv
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).with_name(".env"))
API_BASE_URL = getenv("API_BASE_URL", "https://api.practicesoftwaretesting.com").rstrip("/")
TIMEOUT = 15
