#!/usr/bin/env python3
"""
SDG 3 Disease Predictor - Application Runner (FIXED)
Run this file to start the Flask application
"""

import os
import sys
from app import create_app

def main():
    """Main application entry point"""
    print("🏥 Starting SDG 3 Disease Predictor API...")
    print("🎯 Mission: Good Health and Well-being for All")
    print("=" * 50)

    # Create application
    app = create_app()

    # Ensure directories exist
    os.makedirs('models', exist_ok=True)
    os.makedirs('uploads', exist_ok=True)

    # Initialize database within app context
    with app.app_context():
        try:
            from models import db
            from data_loader import load_initial_data

            print("🔧 Setting up database...")
            db.create_all()

            print("📊 Loading initial data...")
            load_initial_data()

            print("✅ Database setup complete!")

        except Exception as e:
            print(f"❌ Database setup error: {e}")
            print("📋 This might be normal if running for the first time...")

    # Get configuration from environment
    host = os.environ.get('FLASK_HOST', '0.0.0.0')
    port = int(os.environ.get('FLASK_PORT', 5000))
    debug = os.environ.get('FLASK_DEBUG', 'True').lower() in ['true', '1', 'yes']

    print(f"🌐 Server starting on http://{host}:{port}")
    print(f"📋 API Documentation: http://{host}:{port}/")
    print(f"🔧 Debug mode: {debug}")
    print("=" * 50)
    print("📊 Available Endpoints:")
    print("   • POST /api/auth/register - User registration")
    print("   • POST /api/auth/login - User login")  
    print("   • POST /api/predict - Disease prediction")
    print("   • GET  /api/symptoms - Get all symptoms")
    print("   • GET  /api/diseases - Get all diseases")
    print("   • GET  /api/doctors - Get available doctors")
    print("   • POST /api/health-data - Save user health data")
    print("   • GET  /api/health-data - Get user health data")
    print("=" * 50)

    try:
        # Start the Flask development server
        app.run(
            host=host,
            port=port,
            debug=debug,
            threaded=True
        )
    except KeyboardInterrupt:
        print("\n👋 Shutting down SDG 3 Disease Predictor...")
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
