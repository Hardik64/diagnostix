-- SDG 3 Disease Predictor Database Schema
-- SQLite version

-- Users table
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(128) NOT NULL,
    age INTEGER,
    gender VARCHAR(20),
    phone VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Doctors table  
CREATE TABLE IF NOT EXISTS doctors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(128) NOT NULL,
    specialization VARCHAR(100) NOT NULL,
    medical_license VARCHAR(50) NOT NULL,
    hospital VARCHAR(200),
    experience_years INTEGER,
    availability TEXT, -- JSON string for schedule
    verified BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Symptoms master table
CREATE TABLE IF NOT EXISTS symptoms (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    symptom_name VARCHAR(100) UNIQUE NOT NULL,
    category VARCHAR(50) NOT NULL,
    severity_weight REAL DEFAULT 1.0,
    description TEXT
);

-- Diseases master table
CREATE TABLE IF NOT EXISTS diseases (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    disease_name VARCHAR(100) UNIQUE NOT NULL,
    category VARCHAR(50) NOT NULL,
    severity VARCHAR(20) NOT NULL,
    description TEXT,
    prevalence VARCHAR(50),
    prevention_tips TEXT
);

-- Symptom-Disease correlation mapping
CREATE TABLE IF NOT EXISTS symptom_disease_mapping (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    symptom_id INTEGER NOT NULL,
    disease_id INTEGER NOT NULL,
    correlation_weight REAL NOT NULL DEFAULT 1.0,
    confidence_score REAL NOT NULL DEFAULT 0.5,
    FOREIGN KEY (symptom_id) REFERENCES symptoms (id),
    FOREIGN KEY (disease_id) REFERENCES diseases (id)
);

-- User predictions log
CREATE TABLE IF NOT EXISTS predictions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    symptoms_selected TEXT NOT NULL, -- JSON array of symptoms
    predicted_diseases TEXT NOT NULL, -- JSON object with predictions
    probabilities TEXT, -- JSON object with probabilities 
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    model_version VARCHAR(20) DEFAULT '1.0',
    FOREIGN KEY (user_id) REFERENCES users (id)
);

-- User health data (additional metrics)
CREATE TABLE IF NOT EXISTS user_health_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER UNIQUE NOT NULL,
    height REAL, -- cm
    weight REAL, -- kg
    blood_pressure_systolic INTEGER,
    blood_pressure_diastolic INTEGER,
    cholesterol INTEGER, -- mg/dL
    blood_sugar INTEGER, -- mg/dL
    medical_history TEXT, -- JSON string
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (id)
);

-- Appointments table
CREATE TABLE IF NOT EXISTS appointments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    doctor_id INTEGER NOT NULL,
    appointment_date TIMESTAMP NOT NULL,
    status VARCHAR(20) DEFAULT 'scheduled', -- scheduled, completed, cancelled
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (id),
    FOREIGN KEY (doctor_id) REFERENCES doctors (id)
);

-- Indexes for better performance
CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);
CREATE INDEX IF NOT EXISTS idx_doctors_email ON doctors(email);
CREATE INDEX IF NOT EXISTS idx_predictions_user ON predictions(user_id);
CREATE INDEX IF NOT EXISTS idx_predictions_timestamp ON predictions(timestamp);
CREATE INDEX IF NOT EXISTS idx_symptoms_category ON symptoms(category);
CREATE INDEX IF NOT EXISTS idx_diseases_category ON diseases(category);
CREATE INDEX IF NOT EXISTS idx_appointments_user ON appointments(user_id);
CREATE INDEX IF NOT EXISTS idx_appointments_doctor ON appointments(doctor_id);

-- Create views for common queries
CREATE VIEW IF NOT EXISTS user_prediction_summary AS
SELECT 
    u.id as user_id,
    u.name,
    u.email,
    COUNT(p.id) as total_predictions,
    MAX(p.timestamp) as last_prediction_date
FROM users u
LEFT JOIN predictions p ON u.id = p.user_id
GROUP BY u.id, u.name, u.email;

CREATE VIEW IF NOT EXISTS disease_statistics AS
SELECT 
    d.disease_name,
    d.category,
    COUNT(sdm.id) as symptom_count,
    AVG(sdm.correlation_weight) as avg_correlation
FROM diseases d
LEFT JOIN symptom_disease_mapping sdm ON d.id = sdm.disease_id
GROUP BY d.id, d.disease_name, d.category;
