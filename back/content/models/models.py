# from sqlalchemy.orm import mapped_column, Mapped, relationship
# from sqlalchemy import BigInteger, String, ForeignKey

# from auth.models.models import Base, User

# class Track(Base):
#     __tablename__ = "tracks"
#     title: Mapped[str] = mapped_column(String(200), nullable=False)
#     owner_id: Mapped[int] = mapped_column(BigInteger,ForeignKey("users.id",ondelete="CASCADE"),index=True)
#     file_key: Mapped[str] = mapped_column(String, unique=True)
#     owner: Mapped["User"] = relationship(back_populates="tracks")
