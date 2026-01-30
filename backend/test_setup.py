"""
Simple test script to verify backend setup
"""
import sys
print("Python version:", sys.version)
print("\nChecking imports...")

try:
    import fastapi
    print("✓ FastAPI imported successfully")
except Exception as e:
    print("✗ FastAPI import failed:", e)

try:
    import sqlalchemy
    print("✓ SQLAlchemy imported successfully")
except Exception as e:
    print("✗ SQLAlchemy import failed:", e)

try:
    import pydantic
    print("✓ Pydantic imported successfully")
except Exception as e:
    print("✗ Pydantic import failed:", e)

try:
    import google.generativeai as genai
    print("✓ Google Generative AI imported successfully")
except Exception as e:
    print("✗ Google Generative AI import failed:", e)

try:
    from passlib.context import CryptContext
    print("✓ Passlib imported successfully")
except Exception as e:
    print("✗ Passlib import failed:", e)

try:
    from jose import jwt
    print("✓ Python-JOSE imported successfully")
except Exception as e:
    print("✗ Python-JOSE import failed:", e)

print("\nAll core dependencies checked!")
print("\nTrying to import app modules...")

try:
    from app.core.config import settings
    print("✓ Config module imported")
except Exception as e:
    print("✗ Config import failed:", e)

try:
    from app.models.user import User
    print("✓ User model imported")
except Exception as e:
    print("✗ User model import failed:", e)

print("\n✅ Backend setup verification complete!")
