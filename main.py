import json
from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session

import weather_service
import crud
import schemas
import utils
from database import SessionLocal, init_db

# Create FastAPI app
app = FastAPI(title="Weather App", version="1.0.0")

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Initialize database tables on startup
@app.on_event("startup")
def startup_event():
    try:
        init_db()
        print("✓ Database initialized successfully")
    except Exception as e:
        print(f"✗ Database initialization failed: {e}")

@app.get("/")
def root():
    """Root endpoint to verify API is running"""
    return {
        "message": "Weather App API is running!",
        "docs": "/docs",
        "endpoints": {
            "weather": "/weather?query=Toronto",
            "forecast": "/forecast?query=Toronto",
            "info": "/info",
            "records": "/records"
        }
    }

@app.get("/info")
def get_info():
    """Get information about the developer and organization"""
    return {
        "developer": "Syeda Abeeha Zehra",
        "organization": "Product Manager Accelerator",
        "description": "PM Accelerator is focused on helping Product Managers become better at their craft.",
        "linkedin": "https://www.linkedin.com/school/pmaccelerator/"
    }

@app.get("/weather")
def get_weather(query: str = Query(..., description="City name, postal code, or 'lat,lon'")):
    """Get current weather for a location"""
    display = None
    parts = None

    if ',' in query:
        parts = query.split(',')

    lat = lon = None

    if parts:
        try:
            lat = float(parts[0].strip())
            lon = float(parts[1].strip())
        except ValueError:
            lat = lon = None

    if lat is None or lon is None:
        geo = weather_service.geocode_location(query)
        if not geo:
            raise HTTPException(status_code=400, detail="Could not geocode location")
        lat = geo['lat']
        lon = geo['lon']
        display = geo.get('display_name')

    try:
        data = weather_service.get_current_weather_by_coords(lat, lon)
    except Exception as e:
        raise HTTPException(status_code=502, detail=str(e))

    return {
        "location": display or query,
        "lat": lat,
        "lon": lon,
        "weather": data
    }

@app.get("/forecast")
def get_forecast(query: str = Query(..., description="City name, postal code, or 'lat,lon'")):
    """Get 5-day weather forecast for a location"""
    parts = query.split(',') if ',' in query else None
    lat = lon = None

    if parts:
        try:
            lat = float(parts[0].strip())
            lon = float(parts[1].strip())
        except ValueError:
            pass

    if lat is None or lon is None:
        geo = weather_service.geocode_location(query)
        if not geo:
            raise HTTPException(status_code=400, detail="Could not geocode location")
        lat = geo['lat']
        lon = geo['lon']

    try:
        data = weather_service.get_forecast_by_coords(lat, lon)
    except Exception as e:
        raise HTTPException(status_code=502, detail=str(e))

    return {
        "location": query,
        "lat": lat,
        "lon": lon,
        "forecast": data
    }

@app.get("/records")
def list_records(db: Session = Depends(get_db)):
    """List all weather records in the database"""
    try:
        return crud.list_records(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

@app.get("/records/{record_id}")
def get_record(record_id: int, db: Session = Depends(get_db)):
    """Get a specific weather record by ID"""
    rec = crud.get_record(db, record_id)
    if not rec:
        raise HTTPException(status_code=404, detail="Record not found")
    return rec

@app.post("/records")
def create_record(req: schemas.CreateRecordRequest, db: Session = Depends(get_db)):
    """Create a new weather record"""
    geo = weather_service.geocode_location(req.query)
    if not geo:
        raise HTTPException(status_code=400, detail="Could not geocode location")

    try:
        data = weather_service.get_current_weather_by_coords(geo['lat'], geo['lon'])
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Weather API error: {str(e)}")

    rec = crud.create_record(
        db,
        location_name=geo['display_name'],
        lat=geo['lat'],
        lon=geo['lon'],
        start_date=req.start_date,
        end_date=req.end_date,
        data=data
    )
    return rec

@app.put("/records/{record_id}")
def update_record(record_id: int, req: schemas.CreateRecordRequest, db: Session = Depends(get_db)):
    """Update an existing weather record"""
    geo = weather_service.geocode_location(req.query)
    if not geo:
        raise HTTPException(status_code=400, detail="Could not geocode location")

    try:
        data = weather_service.get_current_weather_by_coords(geo['lat'], geo['lon'])
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Weather API error: {str(e)}")

    updated = crud.update_record(
        db,
        record_id,
        location_name=geo['display_name'],
        lat=geo['lat'],
        lon=geo['lon'],
        start_date=req.start_date,
        end_date=req.end_date,
        data=json.dumps(data)
    )
    if not updated:
        raise HTTPException(status_code=404, detail="Record not found")
    return updated

@app.delete("/records/{record_id}")
def delete_record(record_id: int, db: Session = Depends(get_db)):
    """Delete a weather record"""
    success = crud.delete_record(db, record_id)
    if not success:
        raise HTTPException(status_code=404, detail="Record not found")
    return {"message": f"Record {record_id} deleted successfully"}

@app.get("/export")
def export_records(format: str = Query(..., description="Export format: json or csv"), db: Session = Depends(get_db)):
    """Export all records in JSON or CSV format"""
    records = crud.list_records(db)
    if format.lower() == "json":
        return utils.export_records_as_json(records)
    elif format.lower() == "csv":
        return utils.export_records_as_csv(records)
    else:
        raise HTTPException(status_code=400, detail="Invalid format. Use 'json' or 'csv'")

# Print routes on startup for debugging
print("\n" + "="*60)
print("Weather App API - Routes Registered:")
print("="*60)
for route in app.routes:
    if hasattr(route, 'methods') and hasattr(route, 'path'):
        methods = ', '.join(route.methods)
        print(f"  {methods:12} {route.path}")
print("="*60 + "\n")
