from back.db.db import get_session
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated

session = Annotated[AsyncSession, Depends(get_session)]