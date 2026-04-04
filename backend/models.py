# Database Models for SDG 3 Disease Predictor
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    age = db.Column(db.Integer)
    gender = db.Column(db.String(20))
    phone = db.Column(db.String(20))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    predictions = db.relationship('Prediction', backref='user', lazy=True)
    health_data = db.relationship('UserHealthData', backref='user', uselist=False)

    def __repr__(self):
        return f'<User {self.email}>'

class Doctor(db.Model):
    __tablename__ = 'doctors'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    specialization = db.Column(db.String(100), nullable=False)
    medical_license = db.Column(db.String(50), nullable=False)
    hospital = db.Column(db.String(200))
    experience_years = db.Column(db.Integer)
    availability = db.Column(db.Text)  # JSON string for availability schedule
    verified = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Doctor {self.name} - {self.specialization}>'

class Symptom(db.Model):
    __tablename__ = 'symptoms'

    id = db.Column(db.Integer, primary_key=True)
    symptom_name = db.Column(db.String(100), nullable=False, unique=True)
    category = db.Column(db.String(50), nullable=False)
    severity_weight = db.Column(db.Float, default=1.0)
    description = db.Column(db.Text)

    def __repr__(self):
        return f'<Symptom {self.symptom_name}>'

class Disease(db.Model):
    __tablename__ = 'diseases'

    id = db.Column(db.Integer, primary_key=True)
    disease_name = db.Column(db.String(100), nullable=False, unique=True)
    category = db.Column(db.String(50), nullable=False)
    severity = db.Column(db.String(20), nullable=False)
    description = db.Column(db.Text)
    prevalence = db.Column(db.String(50))
    prevention_tips = db.Column(db.Text)

    def __repr__(self):
        return f'<Disease {self.disease_name}>'

class SymptomDiseaseMapping(db.Model):
    __tablename__ = 'symptom_disease_mapping'

    id = db.Column(db.Integer, primary_key=True)
    symptom_id = db.Column(db.Integer, db.ForeignKey('symptoms.id'), nullable=False)
    disease_id = db.Column(db.Integer, db.ForeignKey('diseases.id'), nullable=False)
    correlation_weight = db.Column(db.Float, nullable=False, default=1.0)
    confidence_score = db.Column(db.Float, nullable=False, default=0.5)

    # Relationships
    symptom = db.relationship('Symptom', backref='disease_mappings')
    disease = db.relationship('Disease', backref='symptom_mappings')

class Prediction(db.Model):
    __tablename__ = 'predictions'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    symptoms_selected = db.Column(db.Text, nullable=False)  # JSON string
    predicted_diseases = db.Column(db.Text, nullable=False)  # JSON string
    probabilities = db.Column(db.Text)  # JSON string
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    model_version = db.Column(db.String(20), default='1.0')

    def __repr__(self):
        return f'<Prediction {self.id} for User {self.user_id}>'

class UserHealthData(db.Model):
    __tablename__ = 'user_health_data'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, unique=True)
    height = db.Column(db.Float)  # in cm
    weight = db.Column(db.Float)  # in kg
    blood_pressure_systolic = db.Column(db.Integer)
    blood_pressure_diastolic = db.Column(db.Integer)
    cholesterol = db.Column(db.Integer)  # mg/dL
    blood_sugar = db.Column(db.Integer)  # mg/dL
    medical_history = db.Column(db.Text)  # JSON string
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f'<HealthData for User {self.user_id}>'

class Appointment(db.Model):
    __tablename__ = 'appointments'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=False)
    appointment_date = db.Column(db.DateTime, nullable=False)
    status = db.Column(db.String(20), default='scheduled')  # scheduled, completed, cancelled
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    user = db.relationship('User', backref='appointments')
    doctor = db.relationship('Doctor', backref='appointments')

    def __repr__(self):
        return f'<Appointment {self.id}: User {self.user_id} -> Doctor {self.doctor_id}>'
