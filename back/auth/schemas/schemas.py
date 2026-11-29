from pydantic import BaseModel, Field

class UserGet(BaseModel):
    username: str = Field(min_length=3, max_length=32)

class UserCreate(UserGet):
    password: str