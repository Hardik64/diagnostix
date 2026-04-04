#!/usr/bin/env python3
"""
Machine Learning Model Training Script for SDG 3 Disease Predictor
This script trains and saves ML models for disease prediction
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import StandardScaler, LabelEncoder
import joblib
import os
from datetime import datetime

class ModelTrainer:
    def __init__(self):
        self.models = {}
        self.scalers = {}
        self.encoders = {}
        self.model_performance = {}

    def create_synthetic_dataset(self, disease_name, n_samples=1000):
        """Create synthetic training data for a specific disease"""
        np.random.seed(42)

        # Define symptom correlations for each disease
        disease_correlations = {
            'Heart Disease': {
                'chest_pain': 0.8, 'shortness_breath': 0.7, 'fatigue': 0.6,
                'dizziness': 0.5, 'rapid_heartbeat': 0.7, 'swollen_feet': 0.6,
                'high_bp': 0.8, 'high_cholesterol': 0.7, 'smoking': 0.6,
                'obesity': 0.5, 'age_over_45': 0.6, 'irregular_heartbeat': 0.7,
                'nausea': 0.4, 'sweating': 0.5, 'family_history': 0.6
            },
            'Diabetes': {
                'frequent_urination': 0.8, 'excessive_thirst': 0.8, 'weight_loss': 0.7,
                'fatigue': 0.6, 'blurred_vision': 0.6, 'slow_healing': 0.7,
                'frequent_infections': 0.6, 'increased_hunger': 0.7, 'tingling': 0.6,
                'high_blood_sugar': 0.9, 'family_history': 0.6, 'obesity': 0.7,
                'age_over_45': 0.5, 'high_bp': 0.5, 'fatigue': 0.6
            },
            'Respiratory Disease': {
                'persistent_cough': 0.8, 'shortness_breath': 0.8, 'wheezing': 0.7,
                'chest_pain': 0.6, 'mucus_production': 0.7, 'fatigue': 0.5,
                'respiratory_infections': 0.8, 'rapid_breathing': 0.6,
                'chronic_chest_pain': 0.6, 'night_sweats': 0.5, 'weight_loss': 0.5,
                'smoking_history': 0.8, 'environmental_exposure': 0.6
            }
        }

        correlations = disease_correlations.get(disease_name, {})
        features = list(correlations.keys())

        # Generate positive samples (with disease)
        positive_samples = n_samples // 2
        positive_data = []

        for _ in range(positive_samples):
            sample = {}
            for feature in features:
                correlation = correlations.get(feature, 0.5)
                # Higher chance of symptom if high correlation
                sample[feature] = np.random.choice([0, 1], p=[1-correlation, correlation])
            sample['target'] = 1
            positive_data.append(sample)

        # Generate negative samples (without disease)  
        negative_samples = n_samples - positive_samples
        negative_data = []

        for _ in range(negative_samples):
            sample = {}
            for feature in features:
                correlation = correlations.get(feature, 0.5)
                # Lower chance of symptom if negative sample
                sample[feature] = np.random.choice([0, 1], p=[1-(correlation*0.3), correlation*0.3])
            sample['target'] = 0
            negative_data.append(sample)

        # Combine and create DataFrame
        all_data = positive_data + negative_data
        df = pd.DataFrame(all_data)

        return df

    def prepare_data(self, df, target_column='target'):
        """Prepare data for training"""
        X = df.drop(columns=[target_column])
        y = df[target_column]

        return train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

    def train_random_forest(self, X_train, y_train, disease_name):
        """Train Random Forest model"""
        print(f"🌲 Training Random Forest for {disease_name}...")

        # Hyperparameter tuning
        param_grid = {
            'n_estimators': [100, 200],
            'max_depth': [10, 20, None],
            'min_samples_split': [2, 5],
            'min_samples_leaf': [1, 2]
        }

        rf = RandomForestClassifier(random_state=42)
        grid_search = GridSearchCV(rf, param_grid, cv=3, scoring='accuracy', n_jobs=-1)
        grid_search.fit(X_train, y_train)

        best_model = grid_search.best_estimator_
        return best_model, grid_search.best_params_

    def train_gradient_boosting(self, X_train, y_train, disease_name):
        """Train Gradient Boosting model"""
        print(f"🚀 Training Gradient Boosting for {disease_name}...")

        param_grid = {
            'n_estimators': [100, 200],
            'learning_rate': [0.05, 0.1, 0.15],
            'max_depth': [3, 4, 5]
        }

        gb = GradientBoostingClassifier(random_state=42)
        grid_search = GridSearchCV(gb, param_grid, cv=3, scoring='accuracy', n_jobs=-1)
        grid_search.fit(X_train, y_train)

        best_model = grid_search.best_estimator_
        return best_model, grid_search.best_params_

    def evaluate_model(self, model, X_test, y_test, disease_name, model_type):
        """Evaluate model performance"""
        y_pred = model.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)

        print(f"\n📊 {model_type} Results for {disease_name}:")
        print(f"   Accuracy: {accuracy:.4f}")
        print(f"   Classification Report:")
        print(classification_report(y_test, y_pred, indent=6))

        return {
            'accuracy': accuracy,
            'predictions': y_pred,
            'classification_report': classification_report(y_test, y_pred, output_dict=True)
        }

    def save_model(self, model, disease_name, model_type, performance):
        """Save trained model to disk"""
        os.makedirs('models', exist_ok=True)

        model_filename = f'models/{disease_name.lower().replace(" ", "_")}_{model_type.lower()}.pkl'

        model_data = {
            'model': model,
            'disease_name': disease_name,
            'model_type': model_type,
            'performance': performance,
            'training_date': datetime.now().isoformat(),
            'version': '1.0'
        }

        joblib.dump(model_data, model_filename)
        print(f"   ✅ Model saved: {model_filename}")

        return model_filename

    def train_all_diseases(self):
        """Train models for all disease categories"""
        diseases = ['Heart Disease', 'Diabetes', 'Respiratory Disease']

        print("🤖 Starting ML Model Training for SDG 3 Disease Predictor")
        print("="*60)

        model_summary = {}

        for disease in diseases:
            print(f"\n🏥 Training models for: {disease}")
            print("-" * 40)

            # Create synthetic dataset
            df = self.create_synthetic_dataset(disease, n_samples=2000)
            X_train, X_test, y_train, y_test = self.prepare_data(df)

            print(f"   📊 Dataset: {len(df)} samples, {len(X_train.columns)} features")
            print(f"   📊 Training: {len(X_train)}, Testing: {len(X_test)}")

            disease_results = {}

            # Train Random Forest
            try:
                rf_model, rf_params = self.train_random_forest(X_train, y_train, disease)
                rf_performance = self.evaluate_model(rf_model, X_test, y_test, disease, 'Random Forest')
                rf_filename = self.save_model(rf_model, disease, 'RandomForest', rf_performance)

                disease_results['RandomForest'] = {
                    'model_file': rf_filename,
                    'performance': rf_performance,
                    'best_params': rf_params
                }
            except Exception as e:
                print(f"   ❌ Error training Random Forest: {e}")

            # Train Gradient Boosting
            try:
                gb_model, gb_params = self.train_gradient_boosting(X_train, y_train, disease)
                gb_performance = self.evaluate_model(gb_model, X_test, y_test, disease, 'Gradient Boosting')
                gb_filename = self.save_model(gb_model, disease, 'GradientBoosting', gb_performance)

                disease_results['GradientBoosting'] = {
                    'model_file': gb_filename,
                    'performance': gb_performance,
                    'best_params': gb_params
                }
            except Exception as e:
                print(f"   ❌ Error training Gradient Boosting: {e}")

            model_summary[disease] = disease_results

        # Save training summary
        summary_file = f'models/training_summary_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json'
        import json
        with open(summary_file, 'w') as f:
            json.dump(model_summary, f, indent=2, default=str)

        print("\n" + "="*60)
        print("🎉 Model Training Complete!")
        print(f"📋 Summary saved to: {summary_file}")
        print("="*60)

        return model_summary

def main():
    """Main training function"""
    trainer = ModelTrainer()
    results = trainer.train_all_diseases()

    print("\n🚀 All models trained successfully!")
    print("💡 You can now use these models in your Flask application.")
    print("\n📝 To use the trained models:")
    print("   1. Start the Flask app: python run.py")
    print("   2. The app will automatically load the trained models")
    print("   3. Make predictions via the API endpoints")

if __name__ == '__main__':
    main()
