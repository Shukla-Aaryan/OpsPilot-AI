
import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = os.getenv("APP_NAME", "OpsPilot AI")
APP_VERSION = os.getenv("APP_VERSION", "0.1.0")

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://opspilot:opspilot_password@localhost:5432/opspilot_db"
)
