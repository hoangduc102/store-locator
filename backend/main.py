"""
Store Locator API - FastAPI Backend
Simple CRUD API for gas stations and EV charging stations.
"""

from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from database import engine, get_db, Base, SessionLocal
from models import Location
from schemas import LocationCreate, LocationResponse
from seed import SAMPLE_LOCATIONS

# Create all database tables on startup
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(title="Store Locator API", version="1.0.0")


@app.on_event("startup")
def startup_seed():
    """Tự động seed data khi khởi động (nếu DB trống)."""
    db = SessionLocal()
    try:
        if db.query(Location).count() == 0:
            for data in SAMPLE_LOCATIONS:
                db.add(Location(**data))
            db.commit()
            print("Seeded 5 sample locations.")
    finally:
        db.close()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    """Health check endpoint."""
    return {"message": "Store Locator API is running!"}


@app.get("/locations", response_model=list[LocationResponse])
def get_all_locations(db: Session = Depends(get_db)):
    """Get all locations from the database."""
    locations = db.query(Location).all()
    return locations


@app.get("/locations/{location_id}", response_model=LocationResponse)
def get_location(location_id: int, db: Session = Depends(get_db)):
    """Get a single location by ID."""
    location = db.query(Location).filter(Location.id == location_id).first()
    if not location:
        raise HTTPException(status_code=404, detail="Location not found")
    return location


@app.post("/locations", response_model=LocationResponse, status_code=201)
def create_location(data: LocationCreate, db: Session = Depends(get_db)):
    """Add a new location to the database."""
    new_location = Location(
        name=data.name,
        type=data.type,
        address=data.address,
        latitude=data.latitude,
        longitude=data.longitude,
    )
    db.add(new_location)
    db.commit()
    db.refresh(new_location)       
    return new_location


@app.delete("/locations/{location_id}", status_code=204)
def delete_location(location_id: int, db: Session = Depends(get_db)):
    """Delete a location by ID."""
    location = db.query(Location).filter(Location.id == location_id).first()
    if not location:
        raise HTTPException(status_code=404, detail="Location not found")
    db.delete(location)
    db.commit()
    return None
