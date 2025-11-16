from sqlalchemy.orm import Session
from models import WeatherRecord
import json
from datetime import date


def create_record(db: Session, location_name: str, lat: float | None, lon: float | None, start_date: date | None, end_date: date | None, data: dict):
    rec = WeatherRecord(location_name=location_name, lat=lat, lon=lon, start_date=start_date, end_date=end_date, data=json.dumps(data))
    db.add(rec)
    db.commit()
    db.refresh(rec)
    return rec


def get_record(db: Session, record_id: int):
    return db.query(WeatherRecord).filter(WeatherRecord.id == record_id).first()


def list_records(db: Session, skip: int = 0, limit: int = 100):
    return db.query(WeatherRecord).offset(skip).limit(limit).all()


def update_record(db: Session, record_id: int, **kwargs):
    rec = get_record(db, record_id)
    if not rec:
        return None
    for k, v in kwargs.items():
        if hasattr(rec, k) and v is not None:
            setattr(rec, k, v)
    db.commit()
    db.refresh(rec)
    return rec




def delete_record(db: Session, record_id: int):
    rec = get_record(db, record_id)
    if not rec:
        return False
    db.delete(rec)
    db.commit()
    return True
