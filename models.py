from sqlalchemy import Column, Integer, String, Float, Date, DateTime, Text
from sqlalchemy.sql import func
from database import Base


class WeatherRecord(Base):
    __tablename__ = 'weather_records'
    id = Column(Integer, primary_key=True, index=True)
    location_name = Column(String, index=True)
    lat = Column(Float, nullable=True)
    lon = Column(Float, nullable=True)
    start_date = Column(Date, nullable=True)
    end_date = Column(Date, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    data = Column(Text) # JSON string of weather data
