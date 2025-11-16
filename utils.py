import json
import csv
from io import StringIO
from typing import List


from models import WeatherRecord




def export_records_as_json(records: List[WeatherRecord]):
    out = []
    for r in records:
        out.append({
            'id': r.id,
            'location_name': r.location_name,
            'lat': r.lat,
            'lon': r.lon,
            'start_date': str(r.start_date) if r.start_date else None,
            'end_date': str(r.end_date) if r.end_date else None,
            'created_at': str(r.created_at),
            'data': json.loads(r.data) if r.data else None,
        })
    return json.dumps(out, indent=2)




def export_records_as_csv(records: List[WeatherRecord]):
    output = StringIO()
    writer = csv.writer(output)
    writer.writerow(['id','location_name','lat','lon','start_date','end_date','created_at','data'])
    for r in records:
        writer.writerow([r.id, r.location_name, r.lat, r.lon, r.start_date, r.end_date, r.created_at, r.data])
    return output.getvalue()
