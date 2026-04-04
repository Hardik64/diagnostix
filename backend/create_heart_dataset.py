#!/usr/bin/env python3
"""
Heart Disease Dataset Creator
Creates a sample dataset based on Cleveland Heart Disease data patterns
"""

import pandas as pd
import numpy as np
import os

def create_cleveland_heart_dataset():
    """Create a heart disease dataset based on Cleveland Clinic patterns"""
    
    # Set random seed for reproducibility
    np.random.seed(42)
    
    # Create 303 patients (same as original Cleveland dataset)
    n_patients = 303
    
    # Generate realistic medical data
    data = []
    
    for i in range(n_patients):
        # Demographics
        age = np.random.randint(29, 77)  # Age range from real data
        sex = np.random.choice([0, 1], p=[0.32, 0.68])  # 68% male (real distribution)
        
        # Chest pain type (0-3)
        cp = np.random.choice([0, 1, 2, 3], p=[0.47, 0.16, 0.29, 0.08])
        
        # Resting blood pressure
        trestbps = np.random.normal(131, 17)  # Real mean/std from Cleveland data
        trestbps = max(94, min(200, int(trestbps)))  # Realistic bounds
        
        # Cholesterol
        chol = np.random.normal(246, 51)  # Real distribution
        chol = max(126, min(564, int(chol)))
        
        # Fasting blood sugar > 120 mg/dl
        fbs = np.random.choice([0, 1], p=[0.85, 0.15])
        
        # Resting ECG results
        restecg = np.random.choice([0, 1, 2], p=[0.48, 0.51, 0.01])
        
        # Maximum heart rate
        thalach = np.random.normal(149, 22)
        thalach = max(71, min(202, int(thalach)))
        
        # Exercise induced angina
        exang = np.random.choice([0, 1], p=[0.68, 0.32])
        
        # ST depression
        oldpeak = np.random.exponential(1.04)  # Exponential distribution
        oldpeak = min(6.2, round(oldpeak, 1))
        
        # ST slope
        slope = np.random.choice([0, 1, 2], p=[0.21, 0.46, 0.33])
        
        # Number of major vessels colored by fluoroscopy
        ca = np.random.choice([0, 1, 2, 3], p=[0.59, 0.22, 0.11, 0.08])
        
        # Thalassemia
        thal = np.random.choice([1, 2, 3], p=[0.05, 0.56, 0.39])
        
        # Target (heart disease): based on realistic correlations
        # Higher probability if: older, male, chest pain, high BP, etc.
        risk_score = 0
        risk_score += (age - 29) / 48 * 0.3  # Age factor
        risk_score += sex * 0.2  # Male factor
        risk_score += (cp > 0) * 0.3  # Chest pain factor
        risk_score += (trestbps > 140) * 0.2  # High BP
        risk_score += (chol > 240) * 0.1  # High cholesterol
        risk_score += exang * 0.2  # Exercise angina
        risk_score += (ca > 0) * 0.2  # Vessel blockage
        
        # Add some randomness
        risk_score += np.random.normal(0, 0.1)
        
        # Convert to binary target (0 = no disease, 1 = disease)
        target = 1 if risk_score > 0.5 else 0
        
        # Create patient record
        patient = {
            'age': age,
            'sex': sex,
            'cp': cp,
            'trestbps': trestbps,
            'chol': chol,
            'fbs': fbs,
            'restecg': restecg,
            'thalach': thalach,
            'exang': exang,
            'oldpeak': oldpeak,
            'slope': slope,
            'ca': ca,
            'thal': thal,
            'target': target
        }
        
        data.append(patient)
    
    # Create DataFrame
    df = pd.DataFrame(data)
    
    # Ensure proper distribution (adjust to match real Cleveland data)
    positive_cases = df['target'].sum()
    target_positive_rate = 0.54  # Real Cleveland data has ~54% positive cases
    
    if positive_cases / len(df) < target_positive_rate:
        # Increase positive cases
        diff_needed = int(target_positive_rate * len(df)) - positive_cases
        if diff_needed > 0:
            negative_indices = df[df['target'] == 0].sample(min(diff_needed, len(df[df['target'] == 0]))).index
            df.loc[negative_indices, 'target'] = 1
    
    return df

def main():
    print("🏥 Creating Cleveland-style Heart Disease Dataset...")
    
    # Create dataset
    df = create_cleveland_heart_dataset()
    
    # Ensure datasets directory exists
    os.makedirs('datasets', exist_ok=True)
    
    # Save to CSV
    output_file = 'datasets/heart_disease.csv'
    df.to_csv(output_file, index=False)
    
    print(f"✅ Dataset created: {output_file}")
    print(f"📊 Patients: {len(df)}")
    print(f"📊 Features: {len(df.columns) - 1}")  # Exclude target
    print(f"📊 Heart disease cases: {df['target'].sum()}/{len(df)} ({df['target'].mean():.1%})")
    
    print("\n📋 Dataset Features:")
    print("   • age: Age in years")
    print("   • sex: Gender (0=female, 1=male)")  
    print("   • cp: Chest pain type (0-3)")
    print("   • trestbps: Resting blood pressure")
    print("   • chol: Cholesterol level")
    print("   • fbs: Fasting blood sugar > 120 mg/dl")
    print("   • restecg: Resting ECG results")
    print("   • thalach: Maximum heart rate")
    print("   • exang: Exercise induced angina")
    print("   • oldpeak: ST depression")
    print("   • slope: ST slope")  
    print("   • ca: Number of major vessels")
    print("   • thal: Thalassemia")
    print("   • target: Heart disease (0=no, 1=yes)")
    
    print(f"\n🎯 Now run: python train_real_models.py")
    print(f"   This will train both Heart Disease and Diabetes models!")

if __name__ == '__main__':
    main()
