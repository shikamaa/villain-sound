from sqlalchemy.ext.asyncio import create_async_engine
from core.config import POSTGRES_URL

db_engine = create_async_engine(
    POSTGRES_URL,
    echo=True)

async def get_session():
    async with db_engine.begin() as conn:
        yield conn