"""
Pydantic schemas for request/response validation.
"""

from pydantic import BaseModel


class LocationCreate(BaseModel):
    """Schema for creating a new location (request body)."""
    name: str
    type: str          
    address: str
    latitude: float
    longitude: float


class LocationResponse(BaseModel):
    """Schema for returning a location (response body)."""
    id: int
    name: str
    type: str
    address: str
    latitude: float
    longitude: float

    model_config = {"from_attributes": True}
