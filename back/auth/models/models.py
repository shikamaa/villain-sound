from sqlalchemy.orm import DeclarativeBase, mapped_column, Mapped, relationship
from sqlalchemy import BigInteger, String
from content.models.models import Track

class Base(DeclarativeBase):
    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)

class User(Base):
    __tablename__ = "users"
    username: Mapped[str] = mapped_column(String, unique=True, )
    password: Mapped[str] = mapped_column(String, nullable=False)
    tracks: Mapped[list["Track"]] = relationship(
    back_populates="owner", passive_deletes=True
)