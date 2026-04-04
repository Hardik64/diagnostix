# SDG 3 Disease Predictor - Main Flask Application (FIXED)
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash
import joblib
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import os
import json
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def create_app(config_name=None):
    if config_name is None:
        config_name = os.environ.get('FLASK_CONFIG', 'default')
    
    app = Flask(__name__)

    # Configuration
    from config import config
    app.config.from_object(config[config_name])

    # Initialize extensions
    cors = CORS(app)
    jwt = JWTManager(app)

    # Import and initialize database
    from models import db, User, Doctor, Symptom, Disease, Prediction, UserHealthData
    db.init_app(app)

    # Initialize ML predictor
    from ml_predictor import DiseasePredictor
    predictor = DiseasePredictor()

    @app.route('/')
    def index():
        return jsonify({
            "message": "SDG 3 Disease Predictor API",
            "version": "1.0.0",
            "status": "running",
            "endpoints": {
                "auth": "/api/auth/register, /api/auth/login",
                "prediction": "/api/predict",
                "symptoms": "/api/symptoms",
                "diseases": "/api/diseases",
                "health_data": "/api/health-data"
            }
        })

    # Authentication Routes
    @app.route('/api/auth/register', methods=['POST'])
    def register():
        try:
            data = request.get_json()

            # Check if user exists
            if User.query.filter_by(email=data['email']).first():
                return jsonify({'message': 'Email already registered'}), 400

            # Create new user
            user = User(
                name=data['name'],
                email=data['email'],
                password_hash=generate_password_hash(data['password']),
                age=data.get('age'),
                gender=data.get('gender'),
                phone=data.get('phone')
            )

            db.session.add(user)
            db.session.commit()

            # Create access token
            access_token = create_access_token(identity=user.id)

            return jsonify({
                'message': 'User registered successfully',
                'access_token': access_token,
                'user': {
                    'id': user.id,
                    'name': user.name,
                    'email': user.email
                }
            }), 201

        except Exception as e:
            db.session.rollback()
            return jsonify({'message': f'Registration error: {str(e)}'}), 500

    @app.route('/api/auth/login', methods=['POST'])
    def login():
        try:
            data = request.get_json()
            user = User.query.filter_by(email=data['email']).first()

            if user and check_password_hash(user.password_hash, data['password']):
                access_token = create_access_token(identity=user.id)
                return jsonify({
                    'message': 'Login successful',
                    'access_token': access_token,
                    'user': {
                        'id': user.id,
                        'name': user.name,
                        'email': user.email
                    }
                }), 200
            else:
                return jsonify({'message': 'Invalid credentials'}), 401

        except Exception as e:
            return jsonify({'message': f'Login error: {str(e)}'}), 500

    # Disease Prediction Route
    @app.route('/api/predict', methods=['POST'])
    @jwt_required()
    def predict_disease():
        try:
            user_id = get_jwt_identity()
            data = request.get_json()

            symptoms = data.get('symptoms', [])
            health_data = data.get('health_data', {})

            # Get predictions from ML model
            predictions = predictor.predict_diseases(symptoms, health_data)

            # Save prediction to database
            prediction_record = Prediction(
                user_id=user_id,
                symptoms_selected=json.dumps(symptoms),
                predicted_diseases=json.dumps(predictions),
                timestamp=datetime.utcnow()
            )

            db.session.add(prediction_record)
            db.session.commit()

            return jsonify({
                'predictions': predictions,
                'timestamp': datetime.utcnow().isoformat(),
                'recommendations': predictor.get_recommendations(predictions)
            }), 200

        except Exception as e:
            db.session.rollback()
            return jsonify({'message': f'Prediction error: {str(e)}'}), 500

    # Symptoms Routes
    @app.route('/api/symptoms', methods=['GET'])
    def get_symptoms():
        try:
            symptoms = Symptom.query.all()
            return jsonify([{
                'id': s.id,
                'name': s.symptom_name,
                'category': s.category,
                'severity_weight': s.severity_weight
            } for s in symptoms]), 200
        except Exception as e:
            return jsonify({'message': f'Error fetching symptoms: {str(e)}'}), 500

    # Diseases Routes
    @app.route('/api/diseases', methods=['GET'])
    def get_diseases():
        try:
            diseases = Disease.query.all()
            return jsonify([{
                'id': d.id,
                'name': d.disease_name,
                'category': d.category,
                'severity': d.severity,
                'description': d.description
            } for d in diseases]), 200
        except Exception as e:
            return jsonify({'message': f'Error fetching diseases: {str(e)}'}), 500

    # Health Data Routes
    @app.route('/api/health-data', methods=['POST'])
    @jwt_required()
    def save_health_data():
        try:
            user_id = get_jwt_identity()
            data = request.get_json()

            # Check if user health data exists
            health_data = UserHealthData.query.filter_by(user_id=user_id).first()

            if health_data:
                # Update existing data
                for key, value in data.items():
                    if hasattr(health_data, key):
                        setattr(health_data, key, value)
            else:
                # Create new health data record
                health_data = UserHealthData(
                    user_id=user_id,
                    height=data.get('height'),
                    weight=data.get('weight'),
                    blood_pressure_systolic=data.get('blood_pressure_systolic'),
                    blood_pressure_diastolic=data.get('blood_pressure_diastolic'),
                    cholesterol=data.get('cholesterol'),
                    blood_sugar=data.get('blood_sugar'),
                    medical_history=data.get('medical_history')
                )
                db.session.add(health_data)

            db.session.commit()
            return jsonify({'message': 'Health data saved successfully'}), 200

        except Exception as e:
            db.session.rollback()
            return jsonify({'message': f'Error saving health data: {str(e)}'}), 500

    @app.route('/api/health-data', methods=['GET'])
    @jwt_required()
    def get_health_data():
        try:
            user_id = get_jwt_identity()
            health_data = UserHealthData.query.filter_by(user_id=user_id).first()

            if health_data:
                return jsonify({
                    'height': health_data.height,
                    'weight': health_data.weight,
                    'blood_pressure': {
                        'systolic': health_data.blood_pressure_systolic,
                        'diastolic': health_data.blood_pressure_diastolic
                    },
                    'cholesterol': health_data.cholesterol,
                    'blood_sugar': health_data.blood_sugar,
                    'medical_history': health_data.medical_history
                }), 200
            else:
                return jsonify({'message': 'No health data found'}), 404

        except Exception as e:
            return jsonify({'message': f'Error fetching health data: {str(e)}'}), 500

    # Doctor Routes
    @app.route('/api/doctors', methods=['GET'])
    def get_doctors():
        try:
            doctors = Doctor.query.all()
            return jsonify([{
                'id': d.id,
                'name': d.name,
                'specialization': d.specialization,
                'hospital': d.hospital,
                'experience_years': d.experience_years,
                'availability': d.availability
            } for d in doctors]), 200
        except Exception as e:
            return jsonify({'message': f'Error fetching doctors: {str(e)}'}), 500

    # Analytics Routes
    @app.route('/api/analytics/user-predictions', methods=['GET'])
    @jwt_required()
    def get_user_predictions():
        try:
            user_id = get_jwt_identity()
            predictions = Prediction.query.filter_by(user_id=user_id).order_by(Prediction.timestamp.desc()).all()

            return jsonify([{
                'id': p.id,
                'symptoms': json.loads(p.symptoms_selected),
                'predictions': json.loads(p.predicted_diseases),
                'timestamp': p.timestamp.isoformat()
            } for p in predictions]), 200

        except Exception as e:
            return jsonify({'message': f'Error fetching predictions: {str(e)}'}), 500

    return app

# Create app instance
app = create_app()

if __name__ == '__main__':
    with app.app_context():
        from models import db
        from data_loader import load_initial_data

        print("🔧 Setting up database...")
        db.create_all()

        print("📊 Loading initial data...")
        load_initial_data()

        print("✅ Database setup complete!")

    app.run(debug=True, host='0.0.0.0', port=5000)
