from pydantic import BaseModel, Field, validator
from typing import Optional, Any
from datetime import date


class WeatherQuery(BaseModel):
    query: str


class DateRange(BaseModel):
    start_date: date
    end_date: date


class CreateRecordRequest(BaseModel):
    query: str
    start_date: Optional[date] = None
    end_date: Optional[date] = None

    @validator('end_date')
    def validate_date_range(cls, v, values):
        if v and values.get('start_date'):
            if v < values['start_date']:
                raise ValueError('end_date must be after start_date')
        return v


class WeatherRecordResponse(BaseModel):
    id: int
    location_name: Optional[str]
    lat: Optional[float]
    lon: Optional[float]
    start_date: Optional[date]
    end_date: Optional[date]
    created_at: Optional[str]
    data: Any


class GenericMessage(BaseModel):
    message: str
