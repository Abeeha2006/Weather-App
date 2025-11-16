"""
Run this to diagnose import issues:
python test_imports.py
"""

print("Testing imports...")

try:
    import json
    print("✓ json imported")
except Exception as e:
    print(f"✗ json import failed: {e}")

try:
    from fastapi import FastAPI, Depends, HTTPException, Query
    print("✓ fastapi imported")
except Exception as e:
    print(f"✗ fastapi import failed: {e}")

try:
    from sqlalchemy.orm import Session
    print("✓ sqlalchemy imported")
except Exception as e:
    print(f"✗ sqlalchemy import failed: {e}")

try:
    import weather_service
    print("✓ weather_service imported")
except Exception as e:
    print(f"✗ weather_service import failed: {e}")

try:
    import crud
    print("✓ crud imported")
except Exception as e:
    print(f"✗ crud import failed: {e}")

try:
    import schemas
    print("✓ schemas imported")
except Exception as e:
    print(f"✗ schemas import failed: {e}")

try:
    import utils
    print("✓ utils imported")
except Exception as e:
    print(f"✗ utils import failed: {e}")

try:
    from database import SessionLocal, init_db
    print("✓ database imported")
except Exception as e:
    print(f"✗ database import failed: {e}")

try:
    import main
    print("✓ main imported")
    print(f"✓ App has {len(main.app.routes)} routes")
    print("\nRoutes found:")
    for route in main.app.routes:
        if hasattr(route, 'methods') and hasattr(route, 'path'):
            print(f"  {list(route.methods)} {route.path}")
except Exception as e:
    print(f"✗ main import failed: {e}")
    import traceback
    traceback.print_exc()

print("\nIf all imports succeeded, try starting the server with:")
print("uvicorn main:app --reload")
