# Data Loader for Initial Database Setup
import json
from models import db, Symptom, Disease, SymptomDiseaseMapping, Doctor
from app import app

def load_initial_data():
    """Load initial data into database"""

    # Check if data already exists
    if Symptom.query.count() > 0:
        print("Data already loaded, skipping...")
        return

    print("Loading initial data...")

    # Load symptoms
    symptoms_data = [
        # General symptoms
        {'name': 'Fatigue', 'category': 'General', 'weight': 0.5},
        {'name': 'Fever', 'category': 'General', 'weight': 0.7},
        {'name': 'Chills', 'category': 'General', 'weight': 0.6},
        {'name': 'Weight loss', 'category': 'General', 'weight': 0.6},
        {'name': 'Night sweats', 'category': 'General', 'weight': 0.5},
        {'name': 'Loss of appetite', 'category': 'General', 'weight': 0.4},
        {'name': 'Nausea', 'category': 'General', 'weight': 0.5},
        {'name': 'Vomiting', 'category': 'General', 'weight': 0.5},
        {'name': 'Headache', 'category': 'General', 'weight': 0.4},
        {'name': 'Dizziness', 'category': 'General', 'weight': 0.4},
        {'name': 'Muscle aches', 'category': 'General', 'weight': 0.5},

        # Cardiovascular symptoms
        {'name': 'Chest pain', 'category': 'Cardiovascular', 'weight': 0.8},
        {'name': 'Shortness of breath', 'category': 'Cardiovascular', 'weight': 0.7},
        {'name': 'Rapid heartbeat', 'category': 'Cardiovascular', 'weight': 0.6},
        {'name': 'Irregular heartbeat', 'category': 'Cardiovascular', 'weight': 0.7},
        {'name': 'Swollen ankles/feet', 'category': 'Cardiovascular', 'weight': 0.6},
        {'name': 'High blood pressure', 'category': 'Cardiovascular', 'weight': 0.7},
        {'name': 'High cholesterol', 'category': 'Cardiovascular', 'weight': 0.6},
        {'name': 'Sweating', 'category': 'Cardiovascular', 'weight': 0.4},

        # Respiratory symptoms  
        {'name': 'Persistent cough', 'category': 'Respiratory', 'weight': 0.7},
        {'name': 'Wheezing', 'category': 'Respiratory', 'weight': 0.7},
        {'name': 'Excessive mucus production', 'category': 'Respiratory', 'weight': 0.6},
        {'name': 'Frequent respiratory infections', 'category': 'Respiratory', 'weight': 0.7},
        {'name': 'Rapid breathing', 'category': 'Respiratory', 'weight': 0.6},
        {'name': 'Chronic chest pain', 'category': 'Respiratory', 'weight': 0.6},

        # Gastrointestinal symptoms
        {'name': 'Diarrhea', 'category': 'Gastrointestinal', 'weight': 0.5},
        {'name': 'Changes in bowel habits', 'category': 'Gastrointestinal', 'weight': 0.6},
        {'name': 'Difficulty swallowing', 'category': 'Gastrointestinal', 'weight': 0.6},
        {'name': 'Persistent indigestion', 'category': 'Gastrointestinal', 'weight': 0.4},

        # Urological symptoms
        {'name': 'Frequent urination', 'category': 'Urological', 'weight': 0.6},
        {'name': 'Decreased urination', 'category': 'Urological', 'weight': 0.6},
        {'name': 'Changes in bladder habits', 'category': 'Urological', 'weight': 0.5},
        {'name': 'Unusual bleeding', 'category': 'Urological', 'weight': 0.7},

        # Neurological symptoms
        {'name': 'Blurred vision', 'category': 'Neurological', 'weight': 0.5},
        {'name': 'Tingling in hands/feet', 'category': 'Neurological', 'weight': 0.5},

        # Dermatological symptoms
        {'name': 'Rash', 'category': 'Dermatological', 'weight': 0.4},
        {'name': 'Skin changes', 'category': 'Dermatological', 'weight': 0.5},
        {'name': 'Changes in moles', 'category': 'Dermatological', 'weight': 0.7},
        {'name': 'Itchy skin', 'category': 'Dermatological', 'weight': 0.3},
        {'name': 'Slow healing wounds', 'category': 'Dermatological', 'weight': 0.6},

        # Infectious disease symptoms
        {'name': 'Sore throat', 'category': 'Infectious', 'weight': 0.5},
        {'name': 'Runny nose', 'category': 'Infectious', 'weight': 0.4},
        {'name': 'Cough', 'category': 'Infectious', 'weight': 0.5},
        {'name': 'Swollen lymph nodes', 'category': 'Infectious', 'weight': 0.6},
        {'name': 'Frequent infections', 'category': 'Infectious', 'weight': 0.6},

        # Metabolic symptoms
        {'name': 'Excessive thirst', 'category': 'Metabolic', 'weight': 0.7},
        {'name': 'Unexplained weight loss', 'category': 'Metabolic', 'weight': 0.7},
        {'name': 'Increased hunger', 'category': 'Metabolic', 'weight': 0.6},
        {'name': 'High blood sugar', 'category': 'Metabolic', 'weight': 0.8},

        # Risk factors
        {'name': 'Smoking', 'category': 'Risk Factor', 'weight': 0.7},
        {'name': 'Obesity', 'category': 'Risk Factor', 'weight': 0.6},
        {'name': 'Age over 45', 'category': 'Risk Factor', 'weight': 0.5},
        {'name': 'Age over 50', 'category': 'Risk Factor', 'weight': 0.5},
        {'name': 'Age over 60', 'category': 'Risk Factor', 'weight': 0.6},
        {'name': 'Family history', 'category': 'Risk Factor', 'weight': 0.5},
        {'name': 'Environmental exposure', 'category': 'Risk Factor', 'weight': 0.4},
        {'name': 'Smoking history', 'category': 'Risk Factor', 'weight': 0.7},

        # Additional symptoms
        {'name': 'Metallic taste', 'category': 'General', 'weight': 0.4},
        {'name': 'Muscle cramps', 'category': 'General', 'weight': 0.4},
        {'name': 'Lumps or masses', 'category': 'General', 'weight': 0.8},
        {'name': 'Pain', 'category': 'General', 'weight': 0.5},
        {'name': 'Persistent fatigue', 'category': 'General', 'weight': 0.6}
    ]

    # Add symptoms to database
    for symptom_data in symptoms_data:
        symptom = Symptom(
            symptom_name=symptom_data['name'],
            category=symptom_data['category'],
            severity_weight=symptom_data['weight'],
            description=f"Symptom: {symptom_data['name']}"
        )
        db.session.add(symptom)

    # Load diseases
    diseases_data = [
        {
            'name': 'Heart Disease',
            'category': 'Cardiovascular',
            'severity': 'High',
            'description': 'Cardiovascular diseases affecting the heart and blood vessels',
            'prevalence': 'Very Common',
            'prevention': 'Regular exercise, healthy diet, no smoking, manage stress, regular checkups'
        },
        {
            'name': 'Diabetes',
            'category': 'Metabolic',
            'severity': 'High', 
            'description': 'Metabolic disorder characterized by high blood sugar levels',
            'prevalence': 'Very Common',
            'prevention': 'Maintain healthy weight, exercise regularly, eat balanced diet, limit sugar intake'
        },
        {
            'name': 'Respiratory Disease',
            'category': 'Respiratory',
            'severity': 'Medium to High',
            'description': 'Conditions affecting the lungs and respiratory system',
            'prevalence': 'Common',
            'prevention': 'Avoid smoking, reduce air pollution exposure, exercise regularly, get vaccinated'
        },
        {
            'name': 'Infectious Disease',
            'category': 'Infectious',
            'severity': 'Low to High',
            'description': 'Diseases caused by bacteria, viruses, fungi, or parasites',
            'prevalence': 'Very Common',
            'prevention': 'Good hygiene, vaccinations, safe food practices, avoid contaminated water'
        },
        {
            'name': 'Chronic Kidney Disease',
            'category': 'Renal',
            'severity': 'High',
            'description': 'Progressive loss of kidney function over time',
            'prevalence': 'Common',
            'prevention': 'Control diabetes and blood pressure, healthy diet, regular exercise'
        },
        {
            'name': 'Cancer',
            'category': 'Oncology',
            'severity': 'Very High',
            'description': 'Abnormal cell growth that can spread to other parts of the body',
            'prevalence': 'Common',
            'prevention': 'Regular screenings, healthy lifestyle, avoid tobacco, limit alcohol'
        }
    ]

    # Add diseases to database
    for disease_data in diseases_data:
        disease = Disease(
            disease_name=disease_data['name'],
            category=disease_data['category'],
            severity=disease_data['severity'],
            description=disease_data['description'],
            prevalence=disease_data['prevalence'],
            prevention_tips=disease_data['prevention']
        )
        db.session.add(disease)

    # Sample doctors
    doctors_data = [
        {
            'name': 'Dr. Sarah Johnson',
            'email': 'sarah.johnson@hospital.com',
            'specialization': 'Cardiology',
            'license': 'MD12345',
            'hospital': 'City General Hospital',
            'experience': 15,
            'availability': '{"monday": "9:00-17:00", "tuesday": "9:00-17:00", "wednesday": "9:00-17:00"}'
        },
        {
            'name': 'Dr. Michael Chen',
            'email': 'michael.chen@hospital.com', 
            'specialization': 'Endocrinology',
            'license': 'MD12346',
            'hospital': 'Metro Health Center',
            'experience': 12,
            'availability': '{"monday": "8:00-16:00", "thursday": "8:00-16:00", "friday": "8:00-16:00"}'
        },
        {
            'name': 'Dr. Emily Rodriguez',
            'email': 'emily.rodriguez@hospital.com',
            'specialization': 'Pulmonology', 
            'license': 'MD12347',
            'hospital': 'Regional Medical Center',
            'experience': 18,
            'availability': '{"tuesday": "10:00-18:00", "wednesday": "10:00-18:00", "thursday": "10:00-18:00"}'
        },
        {
            'name': 'Dr. James Wilson',
            'email': 'james.wilson@hospital.com',
            'specialization': 'Internal Medicine',
            'license': 'MD12348', 
            'hospital': 'Community Health Clinic',
            'experience': 20,
            'availability': '{"monday": "7:00-15:00", "tuesday": "7:00-15:00", "friday": "7:00-15:00"}'
        },
        {
            'name': 'Dr. Lisa Thompson',
            'email': 'lisa.thompson@hospital.com',
            'specialization': 'Nephrology',
            'license': 'MD12349',
            'hospital': 'University Medical Center', 
            'experience': 14,
            'availability': '{"wednesday": "9:00-17:00", "thursday": "9:00-17:00", "friday": "9:00-17:00"}'
        },
        {
            'name': 'Dr. Robert Martinez',
            'email': 'robert.martinez@hospital.com',
            'specialization': 'Oncology',
            'license': 'MD12350',
            'hospital': 'Cancer Treatment Center',
            'experience': 22,
            'availability': '{"monday": "8:00-16:00", "tuesday": "8:00-16:00", "wednesday": "8:00-16:00"}'
        }
    ]

    # Add doctors to database
    from werkzeug.security import generate_password_hash
    for doctor_data in doctors_data:
        doctor = Doctor(
            name=doctor_data['name'],
            email=doctor_data['email'],
            password_hash=generate_password_hash('doctor123'),  # Default password
            specialization=doctor_data['specialization'],
            medical_license=doctor_data['license'],
            hospital=doctor_data['hospital'],
            experience_years=doctor_data['experience'],
            availability=doctor_data['availability'],
            verified=True
        )
        db.session.add(doctor)

    try:
        db.session.commit()
        print("✅ Initial data loaded successfully!")
        print(f"   - {len(symptoms_data)} symptoms loaded")
        print(f"   - {len(diseases_data)} diseases loaded") 
        print(f"   - {len(doctors_data)} doctors loaded")

    except Exception as e:
        db.session.rollback()
        print(f"❌ Error loading data: {e}")
