"""
SQLAlchemy model for the locations table.
"""

from sqlalchemy import Column, Integer, String, Float
from database import Base


class Location(Base):
    """Represents a gas station or EV charging station."""

    __tablename__ = "locations"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    type = Column(String, nullable=False)       
    address = Column(String, nullable=False)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
