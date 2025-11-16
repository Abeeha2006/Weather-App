"""
Simplified debug version - save as main_debug.py and run with:
uvicorn main_debug:app --reload
"""

from fastapi import FastAPI

app = FastAPI(title="Weather App Debug")

@app.get("/")
def root():
    return {"message": "Weather App is running!"}

@app.get("/test")
def test():
    return {"status": "success", "message": "Basic endpoint works"}

@app.get("/info")
def get_info():
    return {
        "developer": "Syeda Abeeha Zehra",
        "organization": "Product Manager Accelerator",
        "description": "PM Accelerator is focused on helping Product Managers become better at their craft.",
        "linkedin": "https://www.linkedin.com/school/pmaccelerator/"
    }

print("=" * 50)
print("Debug app loaded successfully!")
print("Routes registered:")
for route in app.routes:
    if hasattr(route, 'methods') and hasattr(route, 'path'):
        print(f"  {list(route.methods)} {route.path}")
print("=" * 50)
