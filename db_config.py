
import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL

# Find and load the .env file
project_root = Path(__file__).resolve().parent.parent
load_dotenv(project_root / ".env")

# Read database details
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

# Check database details
if not all([DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD]):
    raise ValueError("Missing database settings in .env file")

# Create MySQL connection
database_url = URL.create(
    drivername="mysql+pymysql",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=int(DB_PORT),
    database=DB_NAME
)

engine = create_engine(database_url)
