import os
from dotenv import load_dotenv

# Load .env variables
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
SECRET_KEY = os.getenv("SECRET_KEY")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL missing in .env file")

if not SECRET_KEY:
    raise ValueError("SECRET_KEY missing in .env file")
