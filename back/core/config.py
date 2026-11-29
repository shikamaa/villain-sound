from dotenv import load_dotenv
from os import getenv

PG_USER = getenv("PG_USER")
PG_PWD = getenv("PG_PWD")
PG_DB = getenv("PG_DB")

POSTGRES_URL = f"postgresql+asyncpg://{PG_USER}:{PG_PWD}@vbase:5432/{PG_DB}"