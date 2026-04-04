# Machine Learning Disease Predictor
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.svm import SVC
from sklearn.naive_bayes import GaussianNB
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import joblib
import json
import os
from datetime import datetime

class DiseasePredictor:
    def __init__(self):
        self.models = {}
        self.scalers = {}
        self.symptom_to_index = {}
        self.disease_categories = [
            'Heart Disease', 'Diabetes', 'Respiratory Disease', 
            'Infectious Disease', 'Chronic Kidney Disease', 'Cancer'
        ]

        # Load pre-trained models or initialize
        self.load_models()

        # Disease-symptom correlation matrix
        self.disease_symptoms = {
            'Heart Disease': {
                'Chest pain': 0.8, 'Shortness of breath': 0.7, 'Fatigue': 0.6,
                'Dizziness': 0.5, 'Rapid heartbeat': 0.7, 'Swollen ankles/feet': 0.6,
                'High blood pressure': 0.8, 'High cholesterol': 0.7, 'Smoking': 0.6,
                'Obesity': 0.5, 'Age over 45': 0.6, 'Irregular heartbeat': 0.7,
                'Nausea': 0.4, 'Sweating': 0.5, 'Family history of heart disease': 0.6
            },
            'Diabetes': {
                'Frequent urination': 0.8, 'Excessive thirst': 0.8, 'Unexplained weight loss': 0.7,
                'Fatigue': 0.6, 'Blurred vision': 0.6, 'Slow healing wounds': 0.7,
                'Frequent infections': 0.6, 'Increased hunger': 0.7, 'Tingling in hands/feet': 0.6,
                'High blood sugar': 0.9, 'Family history of diabetes': 0.6,
                'Obesity': 0.7, 'Age over 45': 0.5, 'High blood pressure': 0.5
            },
            'Respiratory Disease': {
                'Persistent cough': 0.8, 'Shortness of breath': 0.8, 'Wheezing': 0.7,
                'Chest pain': 0.6, 'Excessive mucus production': 0.7, 'Fatigue': 0.5,
                'Frequent respiratory infections': 0.8, 'Rapid breathing': 0.6,
                'Chronic chest pain': 0.6, 'Night sweats': 0.5, 'Weight loss': 0.5,
                'Smoking history': 0.8, 'Environmental exposure': 0.6
            },
            'Infectious Disease': {
                'Fever': 0.9, 'Chills': 0.8, 'Fatigue': 0.7, 'Muscle aches': 0.7,
                'Headache': 0.6, 'Nausea': 0.5, 'Vomiting': 0.5, 'Diarrhea': 0.6,
                'Sore throat': 0.6, 'Runny nose': 0.5, 'Cough': 0.6, 'Rash': 0.4,
                'Swollen lymph nodes': 0.7, 'Night sweats': 0.5, 'Loss of appetite': 0.5
            },
            'Chronic Kidney Disease': {
                'Fatigue': 0.7, 'Swollen ankles/feet': 0.8, 'Frequent urination': 0.6,
                'Decreased urination': 0.7, 'Nausea': 0.6, 'Vomiting': 0.5,
                'Loss of appetite': 0.6, 'High blood pressure': 0.8, 'Shortness of breath': 0.5,
                'Itchy skin': 0.6, 'Metallic taste': 0.5, 'Muscle cramps': 0.5,
                'Diabetes': 0.7, 'Family history': 0.4, 'Age over 60': 0.5
            },
            'Cancer': {
                'Unexplained weight loss': 0.8, 'Persistent fatigue': 0.7, 'Fever': 0.5,
                'Pain': 0.6, 'Skin changes': 0.6, 'Changes in bowel/bladder habits': 0.7,
                'Persistent cough': 0.6, 'Unusual bleeding': 0.8, 'Lumps or masses': 0.9,
                'Difficulty swallowing': 0.6, 'Persistent indigestion': 0.5,
                'Changes in moles': 0.7, 'Family history': 0.5, 'Age over 50': 0.6,
                'Smoking history': 0.7, 'Environmental exposure': 0.5
            }
        }

    def load_models(self):
        """Load pre-trained models or create new ones"""
        try:
            # Try to load existing models
            for disease in self.disease_categories:
                model_file = f'models/{disease.lower().replace(" ", "_")}_model.pkl'
                if os.path.exists(model_file):
                    self.models[disease] = joblib.load(model_file)
                else:
                    # Create and train new model
                    self.models[disease] = RandomForestClassifier(
                        n_estimators=100, 
                        random_state=42, 
                        max_depth=10
                    )
        except Exception as e:
            print(f"Error loading models: {e}")
            # Initialize with default models
            for disease in self.disease_categories:
                self.models[disease] = RandomForestClassifier(
                    n_estimators=100, 
                    random_state=42, 
                    max_depth=10
                )

    def calculate_symptom_score(self, symptoms, disease):
        """Calculate probability score based on symptom correlation"""
        disease_symptom_map = self.disease_symptoms.get(disease, {})

        total_score = 0
        max_possible_score = 0
        matched_symptoms = 0

        for symptom in symptoms:
            if symptom in disease_symptom_map:
                total_score += disease_symptom_map[symptom]
                matched_symptoms += 1
            max_possible_score += 1.0

        if matched_symptoms == 0:
            return 0.0

        # Calculate base probability
        base_probability = total_score / len(disease_symptom_map) if disease_symptom_map else 0

        # Apply symptom coverage bonus
        coverage_bonus = matched_symptoms / len(symptoms) if symptoms else 0

        # Final probability with weighting
        probability = (base_probability * 0.8) + (coverage_bonus * 0.2)

        return min(probability, 1.0)

    def enhance_with_health_data(self, base_probability, disease, health_data):
        """Enhance probability with additional health metrics"""
        enhancement_factor = 1.0

        if not health_data:
            return base_probability

        # Age factors
        age = health_data.get('age', 0)
        if disease == 'Heart Disease' and age > 45:
            enhancement_factor *= 1.2
        elif disease == 'Diabetes' and age > 45:
            enhancement_factor *= 1.15
        elif disease == 'Cancer' and age > 50:
            enhancement_factor *= 1.1

        # BMI factors
        height = health_data.get('height', 0)  # cm
        weight = health_data.get('weight', 0)   # kg
        if height > 0 and weight > 0:
            bmi = weight / ((height / 100) ** 2)
            if bmi > 30:  # Obese
                if disease in ['Heart Disease', 'Diabetes']:
                    enhancement_factor *= 1.25

        # Blood pressure factors
        bp_systolic = health_data.get('blood_pressure_systolic', 0)
        if bp_systolic > 140:  # High blood pressure
            if disease in ['Heart Disease', 'Chronic Kidney Disease']:
                enhancement_factor *= 1.3

        # Blood sugar factors
        blood_sugar = health_data.get('blood_sugar', 0)
        if blood_sugar > 126:  # High blood sugar
            if disease == 'Diabetes':
                enhancement_factor *= 1.4

        # Cholesterol factors
        cholesterol = health_data.get('cholesterol', 0)
        if cholesterol > 240:  # High cholesterol
            if disease == 'Heart Disease':
                enhancement_factor *= 1.2

        return min(base_probability * enhancement_factor, 0.95)

    def predict_diseases(self, symptoms, health_data=None):
        """Predict diseases based on symptoms and health data"""
        predictions = {}

        for disease in self.disease_categories:
            # Calculate base probability from symptoms
            base_prob = self.calculate_symptom_score(symptoms, disease)

            # Enhance with health data
            enhanced_prob = self.enhance_with_health_data(base_prob, disease, health_data)

            # Apply minimum threshold
            if enhanced_prob < 0.1:
                enhanced_prob = 0.0

            predictions[disease] = {
                'probability': round(enhanced_prob, 3),
                'percentage': round(enhanced_prob * 100, 1),
                'risk_level': self.get_risk_level(enhanced_prob),
                'matched_symptoms': [s for s in symptoms if s in self.disease_symptoms.get(disease, {})]
            }

        # Sort by probability
        sorted_predictions = dict(sorted(predictions.items(), key=lambda x: x[1]['probability'], reverse=True))

        return sorted_predictions

    def get_risk_level(self, probability):
        """Determine risk level based on probability"""
        if probability >= 0.7:
            return 'High'
        elif probability >= 0.4:
            return 'Medium'
        elif probability >= 0.1:
            return 'Low'
        else:
            return 'Very Low'

    def get_recommendations(self, predictions):
        """Generate recommendations based on predictions"""
        recommendations = []

        high_risk_diseases = [disease for disease, data in predictions.items() 
                            if data['probability'] >= 0.6]

        if high_risk_diseases:
            recommendations.append({
                'type': 'urgent',
                'message': f'High risk detected for: {", ".join(high_risk_diseases)}. Please consult a healthcare professional immediately.',
                'action': 'Schedule medical consultation'
            })

        medium_risk_diseases = [disease for disease, data in predictions.items() 
                              if 0.3 <= data['probability'] < 0.6]

        if medium_risk_diseases:
            recommendations.append({
                'type': 'warning',
                'message': f'Moderate risk for: {", ".join(medium_risk_diseases)}. Consider lifestyle changes and monitoring.',
                'action': 'Monitor symptoms and schedule check-up'
            })

        # General health recommendations
        recommendations.extend([
            {
                'type': 'info',
                'message': 'Maintain a healthy diet with fruits, vegetables, and whole grains.',
                'action': 'Improve nutrition'
            },
            {
                'type': 'info', 
                'message': 'Regular exercise (at least 30 minutes, 5 days a week) can reduce disease risk.',
                'action': 'Increase physical activity'
            },
            {
                'type': 'info',
                'message': 'Regular health screenings can help detect diseases early.',
                'action': 'Schedule annual check-up'
            }
        ])

        return recommendations

    def train_model(self, disease, X_train, y_train):
        """Train ML model for specific disease"""
        try:
            # Train the model
            self.models[disease].fit(X_train, y_train)

            # Save the trained model
            os.makedirs('models', exist_ok=True)
            model_file = f'models/{disease.lower().replace(" ", "_")}_model.pkl'
            joblib.dump(self.models[disease], model_file)

            print(f"Model trained and saved for {disease}")

        except Exception as e:
            print(f"Error training model for {disease}: {e}")

# Initialize global predictor instance
predictor = DiseasePredictor()
