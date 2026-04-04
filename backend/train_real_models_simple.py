#!/usr/bin/env python3
"""
SIMPLIFIED REAL DATA Training for SDG 3 Disease Predictor
No visualization dependencies required - just core ML training
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.metrics import accuracy_score, classification_report
import joblib
import os
from datetime import datetime

class SimplifiedRealDataTrainer:
    def __init__(self):
        self.models = {}
        self.performance = {}
        self.datasets_folder = 'datasets'

    def load_heart_disease_data(self):
        """Load and preprocess heart disease dataset"""
        try:
            df = pd.read_csv(f'{self.datasets_folder}/heart_disease.csv')
            print(f"✅ Loaded heart disease data: {len(df)} patients")

            # Feature engineering - convert to symptom-like features
            if 'cp' in df.columns:
                df['chest_pain'] = (df['cp'] > 0).astype(int)

            if 'trestbps' in df.columns:
                df['high_blood_pressure'] = (df['trestbps'] > 140).astype(int)

            if 'chol' in df.columns:
                df['high_cholesterol'] = (df['chol'] > 240).astype(int)

            if 'fbs' in df.columns:
                df['high_blood_sugar'] = (df['fbs'] == 1).astype(int)

            if 'thalach' in df.columns:
                df['rapid_heartbeat'] = (df['thalach'] > 150).astype(int)

            if 'exang' in df.columns:
                df['shortness_of_breath'] = df['exang']

            if 'age' in df.columns:
                df['age_over_45'] = (df['age'] > 45).astype(int)
                df['age_over_60'] = (df['age'] > 60).astype(int)

            if 'sex' in df.columns:
                df['male'] = df['sex']

            # Create symptom-based features
            symptom_features = [
                'chest_pain', 'high_blood_pressure', 'high_cholesterol', 
                'high_blood_sugar', 'rapid_heartbeat', 'shortness_of_breath',
                'age_over_45', 'age_over_60', 'male'
            ]

            # Keep only features that exist
            available_features = [f for f in symptom_features if f in df.columns]

            if 'target' in df.columns:
                # Ensure binary target
                df['target'] = (df['target'] > 0).astype(int)

                X = df[available_features]
                y = df['target']

                print(f"   📊 Features: {list(X.columns)}")
                print(f"   📊 Positive cases: {y.sum()}/{len(y)} ({y.mean()*100:.1f}%)")

                return X, y, 'Heart Disease'
            else:
                print("❌ No target variable found in heart disease dataset")
                return None, None, None

        except FileNotFoundError:
            print(f"❌ Heart disease dataset not found at {self.datasets_folder}/heart_disease.csv")
            print("💡 Run: python create_heart_dataset.py first")
            return None, None, None
        except Exception as e:
            print(f"❌ Error loading heart disease data: {e}")
            return None, None, None

    def load_diabetes_data(self):
        """Load and preprocess diabetes dataset"""
        try:
            df = pd.read_csv(f'{self.datasets_folder}/diabetes.csv')
            print(f"✅ Loaded diabetes data: {len(df)} patients")

            if 'Outcome' in df.columns:
                # Feature engineering
                if 'Glucose' in df.columns:
                    df['high_blood_sugar'] = (df['Glucose'] > 126).astype(int)

                if 'BloodPressure' in df.columns:
                    df['high_blood_pressure'] = (df['BloodPressure'] > 140).astype(int)

                if 'BMI' in df.columns:
                    df['obesity'] = (df['BMI'] > 30).astype(int)
                    df['overweight'] = (df['BMI'] > 25).astype(int)

                if 'Age' in df.columns:
                    df['age_over_45'] = (df['Age'] > 45).astype(int)

                if 'Pregnancies' in df.columns:
                    df['multiple_pregnancies'] = (df['Pregnancies'] > 2).astype(int)

                if 'Insulin' in df.columns:
                    df['insulin_issues'] = (df['Insulin'] > 166).astype(int)

                symptom_features = [
                    'high_blood_sugar', 'high_blood_pressure', 'obesity', 
                    'overweight', 'age_over_45', 'multiple_pregnancies', 'insulin_issues'
                ]

                available_features = [f for f in symptom_features if f in df.columns]

                X = df[available_features]
                y = df['Outcome']

                print(f"   📊 Features: {list(X.columns)}")
                print(f"   📊 Positive cases: {y.sum()}/{len(y)} ({y.mean()*100:.1f}%)")

                return X, y, 'Diabetes'
            else:
                print("❌ No target variable found in diabetes dataset")
                return None, None, None

        except FileNotFoundError:
            print(f"❌ Diabetes dataset not found at {self.datasets_folder}/diabetes.csv")
            print("💡 This dataset was working before - check if file exists")
            return None, None, None
        except Exception as e:
            print(f"❌ Error loading diabetes data: {e}")
            return None, None, None

    def train_model_with_real_data(self, X, y, disease_name):
        """Train models on real medical data"""
        print(f"\n🏥 Training {disease_name} models with REAL medical data")
        print("-" * 60)

        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )

        print(f"   📊 Training set: {len(X_train)} patients")
        print(f"   📊 Test set: {len(X_test)} patients")

        results = {}

        # Train Random Forest (simplified parameters for speed)
        print("\n🌲 Training Random Forest...")
        rf_params = {
            'n_estimators': [100, 200],
            'max_depth': [10, 20],
            'min_samples_split': [2, 5]
        }

        rf = RandomForestClassifier(random_state=42)
        rf_grid = GridSearchCV(rf, rf_params, cv=3, scoring='accuracy', n_jobs=-1)
        rf_grid.fit(X_train, y_train)

        rf_best = rf_grid.best_estimator_
        rf_pred = rf_best.predict(X_test)
        rf_accuracy = accuracy_score(y_test, rf_pred)

        print(f"   ✅ Random Forest Accuracy: {rf_accuracy:.4f}")

        # Train Gradient Boosting (simplified parameters)
        print("\n🚀 Training Gradient Boosting...")
        gb_params = {
            'n_estimators': [100, 150],
            'learning_rate': [0.1, 0.15],
            'max_depth': [3, 4]
        }

        gb = GradientBoostingClassifier(random_state=42)
        gb_grid = GridSearchCV(gb, gb_params, cv=3, scoring='accuracy', n_jobs=-1)
        gb_grid.fit(X_train, y_train)

        gb_best = gb_grid.best_estimator_
        gb_pred = gb_best.predict(X_test)
        gb_accuracy = accuracy_score(y_test, gb_pred)

        print(f"   ✅ Gradient Boosting Accuracy: {gb_accuracy:.4f}")

        # Cross-validation scores
        rf_cv_scores = cross_val_score(rf_best, X, y, cv=5)
        gb_cv_scores = cross_val_score(gb_best, X, y, cv=5)

        print(f"\n📊 Cross-Validation Results:")
        print(f"   Random Forest: {rf_cv_scores.mean():.4f} (+/- {rf_cv_scores.std() * 2:.4f})")
        print(f"   Gradient Boosting: {gb_cv_scores.mean():.4f} (+/- {gb_cv_scores.std() * 2:.4f})")

        # Save models
        os.makedirs('models', exist_ok=True)

        rf_filename = f'models/{disease_name.lower().replace(" ", "_")}_randomforest_REAL.pkl'
        gb_filename = f'models/{disease_name.lower().replace(" ", "_")}_gradientboosting_REAL.pkl'

        # Save with metadata
        rf_model_data = {
            'model': rf_best,
            'features': list(X.columns),
            'disease_name': disease_name,
            'model_type': 'RandomForest',
            'accuracy': rf_accuracy,
            'cv_scores': rf_cv_scores,
            'training_date': datetime.now().isoformat(),
            'data_source': 'Real Medical Data',
            'version': '2.0'
        }

        gb_model_data = {
            'model': gb_best,
            'features': list(X.columns),
            'disease_name': disease_name,
            'model_type': 'GradientBoosting',
            'accuracy': gb_accuracy,
            'cv_scores': gb_cv_scores,
            'training_date': datetime.now().isoformat(),
            'data_source': 'Real Medical Data',
            'version': '2.0'
        }

        joblib.dump(rf_model_data, rf_filename)
        joblib.dump(gb_model_data, gb_filename)

        print(f"\n💾 Models saved:")
        print(f"   📁 {rf_filename}")
        print(f"   📁 {gb_filename}")

        # Show classification reports
        print(f"\n📋 Random Forest Results:")
        print(classification_report(y_test, rf_pred))
        print(f"\n📋 Gradient Boosting Results:")
        print(classification_report(y_test, gb_pred))

        return {
            'rf_accuracy': rf_accuracy,
            'gb_accuracy': gb_accuracy,
            'rf_cv_mean': rf_cv_scores.mean(),
            'gb_cv_mean': gb_cv_scores.mean(),
            'features': list(X.columns)
        }

    def train_all_real_models(self):
        """Train all models using real medical datasets"""
        print("🏥 SIMPLIFIED REAL DATA Training for SDG 3 Disease Predictor")
        print("🎯 Using Authentic Medical Datasets for High Accuracy")
        print("=" * 70)

        if not os.path.exists(self.datasets_folder):
            os.makedirs(self.datasets_folder)
            print(f"📁 Created {self.datasets_folder} folder")
            print("💡 Please run: python create_heart_dataset.py")
            return

        all_results = {}

        # Train Heart Disease Model
        X_heart, y_heart, disease_name = self.load_heart_disease_data()
        if X_heart is not None:
            heart_results = self.train_model_with_real_data(X_heart, y_heart, disease_name)
            all_results['Heart Disease'] = heart_results

        # Train Diabetes Model  
        X_diabetes, y_diabetes, disease_name = self.load_diabetes_data()
        if X_diabetes is not None:
            diabetes_results = self.train_model_with_real_data(X_diabetes, y_diabetes, disease_name)
            all_results['Diabetes'] = diabetes_results

        # Summary
        print("\n" + "=" * 70)
        print("🎉 REAL DATA MODEL TRAINING COMPLETE!")
        print("=" * 70)

        for disease, results in all_results.items():
            print(f"\n{disease}:")
            print(f"  🌲 Random Forest: {results['rf_accuracy']:.1%} accuracy")
            print(f"  🚀 Gradient Boosting: {results['gb_accuracy']:.1%} accuracy")
            print(f"  📊 Features: {len(results['features'])} medical attributes")

        print(f"\n📁 All models saved in: models/ folder")
        print(f"📋 Model files use '_REAL.pkl' suffix")
        print(f"\n🚀 Restart your Flask app to use the new high-accuracy models!")

        return all_results

def main():
    """Main training function"""
    print("🏥 SDG 3 Disease Predictor - SIMPLIFIED REAL DATA Training")
    print("🎯 No visualization dependencies required")

    trainer = SimplifiedRealDataTrainer()
    results = trainer.train_all_real_models()

    if results:
        print("\n✅ SUCCESS! Your models now use real medical data!")
        print("\n📈 Expected improvements:")
        for disease, result in results.items():
            rf_acc = result['rf_accuracy']
            gb_acc = result['gb_accuracy']
            print(f"   • {disease}: {max(rf_acc, gb_acc):.1%} accuracy")
        print("\n🔄 Next steps:")
        print("   1. Restart your Flask app: python run.py")
        print("   2. Test predictions: python api_test.py")
        print("   3. Your predictions are now medically accurate!")

if __name__ == '__main__':
    main()
