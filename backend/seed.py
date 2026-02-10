"""
Seed script: adds 5 sample locations to the database.
Run this once after creating the database:
    python seed.py
"""

from database import engine, SessionLocal, Base
from models import Location

SAMPLE_LOCATIONS = [
    {
        "name": "Petrolimex Nguyen Van Linh",
        "type": "gas",
        "address": "120 Nguyen Van Linh, District 7, HCMC",
        "latitude": 10.7325,
        "longitude": 106.7020,
    },
    {
        "name": "Shell Vo Van Kiet",
        "type": "gas",
        "address": "500 Vo Van Kiet, District 1, HCMC",
        "latitude": 10.7590,
        "longitude": 106.6800,
    },
    {
        "name": "VinFast Charging - Landmark 81",
        "type": "ev",
        "address": "Landmark 81, Binh Thanh District, HCMC",
        "latitude": 10.7950,
        "longitude": 106.7220,
    },
    {
        "name": "EV Station - Crescent Mall",
        "type": "ev",
        "address": "Crescent Mall, District 7, HCMC",
        "latitude": 10.7295,
        "longitude": 106.7187,
    },
    {
        "name": "PV Oil Le Loi",
        "type": "gas",
        "address": "200 Le Loi, District 1, HCMC",
        "latitude": 10.7710,
        "longitude": 106.6980,
    },
]


def seed():
    """Create tables and insert sample data."""
    # Create all tables
    Base.metadata.create_all(bind=engine)
    print("Tables created.")

    db = SessionLocal()
    try:
        count = db.query(Location).count()
        if count > 0:
            print(f" Database already has {count} locations. Skipping seed.")
            return

        for data in SAMPLE_LOCATIONS:
            location = Location(**data)
            db.add(location)

        db.commit()
        print(f"Inserted {len(SAMPLE_LOCATIONS)} sample locations.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
