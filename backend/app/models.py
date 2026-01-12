from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True)
    from_user = Column(String(50), ForeignKey("users.username"), nullable=False)
    to_user = Column(String(50), ForeignKey("users.username"), nullable=True)
    content = Column(Text, nullable=False)
    is_private = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
