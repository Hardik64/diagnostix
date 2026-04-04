#!/usr/bin/env python3
"""
Quick startup test to verify all imports work
"""

def test_imports():
    print("🧪 Testing imports...")

    try:
        print("   ✅ Flask imports...")
        from flask import Flask

        print("   ✅ Database imports...")
        from models import db, User, Doctor, Symptom, Disease

        print("   ✅ ML predictor imports...")
        from ml_predictor import DiseasePredictor

        print("   ✅ App creation...")
        from app import create_app
        app = create_app()

        print("✅ All imports successful!")
        return True

    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("💡 Try: pip install -r requirements.txt")
        return False

    except Exception as e:
        print(f"❌ Other error: {e}")
        return False

if __name__ == '__main__':
    if test_imports():
        print("\n🎉 System is ready to run!")
        print("▶️  Run: python run.py")
    else:
        print("\n❌ Fix the errors above before running the app")
