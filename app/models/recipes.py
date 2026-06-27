from sqlalchemy import Column, Integer, String, Text, DateTime, func

from app.database import Base

class Recipe(Base):
    __tablename__ = "recipes"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, nullable=False)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    cuisine = Column(String, nullable=True)
    diet = Column(String, nullable=True)
    prep_time_minutes = Column(Integer, nullable=True)
    total_time_minutes = Column(Integer, nullable=True)
    image_url = Column(String, nullable=True)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
