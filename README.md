<p align="center">
  <img src="https://img.shields.io/badge/DiagnostiX-AI%20Health%20Screening-6C63FF?style=for-the-badge&logo=activity&logoColor=white" alt="DiagnostiX" />
</p>

<h1 align="center">🩺 DiagnostiX</h1>

<p align="center">
  <strong>AI-Powered Multi-Disease Risk Screening Platform</strong><br/>
  Symptom-based preliminary health assessments using Random Forest classifiers
</p>

<p align="center">
  <img src="https://img.shields.io/badge/React-19.x-61DAFB?logo=react&logoColor=white" alt="React" />
  <img src="https://img.shields.io/badge/Vite-8.x-646CFF?logo=vite&logoColor=white" alt="Vite" />
  <img src="https://img.shields.io/badge/Flask-2.3-000000?logo=flask&logoColor=white" alt="Flask" />
  <img src="https://img.shields.io/badge/scikit--learn-1.9-F7931E?logo=scikitlearn&logoColor=white" alt="scikit-learn" />
  <img src="https://img.shields.io/badge/SQLite-3-003B57?logo=sqlite&logoColor=white" alt="SQLite" />
  <img src="https://img.shields.io/badge/License-MIT-green?style=flat" alt="MIT License" />
</p>

---

## 📖 Table of Contents

- [Overview](#-overview)
- [Features & Functionalities](#-features--functionalities)
- [System Architecture](#-system-architecture)
- [Project Structure](#-project-structure)
- [Tech Stack](#-tech-stack)
- [Supported Diseases & Symptoms](#-supported-diseases--symptoms)
- [How It Works](#-how-it-works)
- [ML Pipeline](#-ml-pipeline)
- [API Reference](#-api-reference)
- [Installation & Setup](#-installation--setup)
- [Usage Guide](#-usage-guide)
- [Disclaimer](#-disclaimer)
- [License](#-license)

---

## 🔍 Overview

**DiagnostiX** is a full-stack web application that provides AI-powered preliminary health risk screenings for **four major diseases**: Heart Disease, Diabetes, Chronic Kidney Disease (CKD), and Liver Disease. Users select observable symptoms through an interactive drag-and-drop interface, provide basic physical metrics (age, sex, height, weight), and receive an instant risk probability assessment powered by trained **Random Forest Classifier** models.

> ⚠️ **DiagnostiX is intended for educational and preliminary screening purposes only. It is NOT a substitute for professional medical diagnosis.**

---

## ✨ Features & Functionalities

### 🧠 AI-Powered Disease Prediction
- Multi-disease risk assessment across 4 major conditions
- Random Forest Classifier ensemble models trained on 1,000+ synthetic samples per disease
- Real-time probability scoring with risk levels (Low / Medium / High)
- ~91% average model accuracy across all disease categories

### 🎯 Interactive Symptom Assessment
- **Drag-and-drop** symptom selection interface
- Click-to-toggle symptom cards with descriptive tooltips
- Disease-specific symptom panels (6–9 symptoms per disease)
- Auto-calculated BMI from height and weight inputs
- BMI categorization (Underweight / Normal / Overweight / Obese)

### 🔐 User Authentication & Security
- JWT (JSON Web Token) based authentication with 24-hour token expiry
- Secure password hashing using Werkzeug's `generate_password_hash`
- User registration with username, password, and optional email
- Protected routes ensuring only authenticated users access assessments

### 📊 Results & Recommendations
- Animated risk gauge visualization with percentage counter
- Color-coded risk levels (Green → Low, Yellow → Medium, Red → High)
- Disease-specific clinical recommendations based on risk severity
- Submitted parameter summary (vitals + selected symptoms)

### 📜 Assessment History
- Persistent prediction history stored in SQLite database
- Chronological listing with disease type, risk %, and risk level
- Detailed modal view showing all submitted inputs and symptoms
- Per-user data isolation (each user sees only their own history)

### 🌐 Bilingual Support (i18n)
- Full English and Hindi language support
- All UI labels, symptom names, and navigation items are translated
- Language preference persisted in `localStorage`
- Toggle language from the header navigation

### 🎨 UI/UX Design
- Glassmorphism-styled cards with backdrop blur effects
- Dark/Light theme support
- Smooth CSS animations (fade-in, scale-up, slide-up, bounce, pulse)
- Fully responsive layout for desktop and mobile devices
- Lucide React icon library for consistent iconography

### 📬 Contact Page
- Contact form with name, email, subject, and message fields
- Form validation with success/error alerts

---

## 🏗 System Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                          CLIENT (Browser)                          │
│                                                                     │
│  ┌───────────────────────────────────────────────────────────────┐  │
│  │                    React 19 + Vite 8                          │  │
│  │                                                               │  │
│  │  ┌──────────┐  ┌────────────┐  ┌──────────┐  ┌───────────┐  │  │
│  │  │   Home   │  │ Assessment │  │ Results  │  │  History  │  │  │
│  │  └──────────┘  └────────────┘  └──────────┘  └───────────┘  │  │
│  │  ┌──────────┐  ┌────────────┐  ┌──────────┐  ┌───────────┐  │  │
│  │  │  Login   │  │   Signup   │  │Dashboard │  │  Contact  │  │  │
│  │  └──────────┘  └────────────┘  └──────────┘  └───────────┘  │  │
│  │                                                               │  │
│  │  ┌─────────────────────┐  ┌─────────────────────────────┐    │  │
│  │  │   AuthContext        │  │   LanguageContext (i18n)    │    │  │
│  │  │   (JWT + State)      │  │   (EN / HI translations)   │    │  │
│  │  └─────────────────────┘  └─────────────────────────────┘    │  │
│  └───────────────────────────────────────────────────────────────┘  │
│                              │ HTTP (REST API)                      │
│                              ▼                                      │
│  ┌───────────────────────────────────────────────────────────────┐  │
│  │                   Flask 2.3 Backend                           │  │
│  │                                                               │  │
│  │  ┌──────────────┐  ┌──────────────┐  ┌────────────────────┐  │  │
│  │  │  Auth Routes │  │ Predict API  │  │  History API       │  │  │
│  │  │  /register   │  │  /predict    │  │  /history          │  │  │
│  │  │  /login      │  │              │  │                    │  │  │
│  │  └──────────────┘  └──────┬───────┘  └────────────────────┘  │  │
│  │                           │                                   │  │
│  │                    ┌──────▼───────┐                           │  │
│  │                    │  ML Engine   │                           │  │
│  │                    │              │                           │  │
│  │         ┌──────────┴──────────────┴──────────┐               │  │
│  │         │  Heart │ Diabetes │ Kidney │ Liver  │               │  │
│  │         │  Model │  Model   │ Model  │ Model  │               │  │
│  │         └────────┴──────────┴────────┴────────┘               │  │
│  │                    │                                           │  │
│  │            ┌───────▼───────┐                                  │  │
│  │            │   SQLite DB   │                                  │  │
│  │            │ (diagnostix.db)│                                  │  │
│  │            └───────────────┘                                  │  │
│  └───────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────┘
```

### Data Flow

```
User Input ──► React Frontend ──► REST API (POST /api/predict)
                                        │
                                        ▼
                              Feature Extraction
                              (age, sex, bmi, symptom binaries)
                                        │
                                        ▼
                              StandardScaler Transform
                                        │
                                        ▼
                              Random Forest Prediction
                              (predict + predict_proba)
                                        │
                                ┌───────┴───────┐
                                ▼               ▼
                          Risk Score      Risk Level
                         (0-100%)     (Low/Medium/High)
                                │
                                ▼
                        Store in SQLite
                                │
                                ▼
                      JSON Response ──► React Results Page
```

---

## 📁 Project Structure

```
DiagnostiX/
├── Backend/
│   ├── app.py                    # Flask server, REST API routes, JWT auth
│   ├── train_model.py            # ML training script (dataset generation + model training)
│   ├── requirements.txt          # Python dependencies
│   ├── diagnostix.db             # SQLite database (users + predictions)
│   ├── heart_disease.csv         # Generated heart disease training data
│   ├── diabetes_disease.csv      # Generated diabetes training data
│   ├── kidney_disease.csv        # Generated kidney disease training data
│   ├── liver_disease.csv         # Generated liver disease training data
│   └── models/
│       ├── heart_model.pkl       # Trained heart disease classifier
│       ├── heart_scaler.pkl      # Heart feature scaler
│       ├── heart_features.pkl    # Heart feature names list
│       ├── diabetes_model.pkl    # Trained diabetes classifier
│       ├── diabetes_scaler.pkl   # Diabetes feature scaler
│       ├── diabetes_features.pkl # Diabetes feature names list
│       ├── kidney_model.pkl      # Trained kidney disease classifier
│       ├── kidney_scaler.pkl     # Kidney feature scaler
│       ├── kidney_features.pkl   # Kidney feature names list
│       ├── liver_model.pkl       # Trained liver disease classifier
│       ├── liver_scaler.pkl      # Liver feature scaler
│       └── liver_features.pkl    # Liver feature names list
│
├── Frontend/
│   ├── index.html                # HTML entry point
│   ├── package.json              # npm dependencies and scripts
│   ├── vite.config.js            # Vite build configuration
│   ├── public/                   # Static assets
│   └── src/
│       ├── main.jsx              # React entry point
│       ├── App.jsx               # Root component with routing
│       ├── App.css               # App-level styles
│       ├── index.css             # Global design system and styles
│       ├── assets/               # Static assets (images, etc.)
│       ├── components/
│       │   ├── Header.jsx        # Navigation bar with theme/language toggles
│       │   └── Footer.jsx        # Footer component
│       ├── context/
│       │   ├── AuthContext.jsx   # JWT authentication state management
│       │   └── LanguageContext.jsx # i18n translations (English + Hindi)
│       └── pages/
│           ├── Home.jsx          # Landing page with features and workflow
│           ├── Login.jsx         # User login form
│           ├── Signup.jsx        # User registration form
│           ├── Dashboard.jsx     # User dashboard with action cards
│           ├── Assessment.jsx    # Disease selection + symptom picker + vitals form
│           ├── Results.jsx       # Risk gauge, recommendations, input summary
│           ├── History.jsx       # Past assessment records with detail modal
│           └── Contact.jsx       # Contact form page
│
├── README.md
├── LICENSE                       # MIT License
└── .gitignore
```

---

## 🛠 Tech Stack

| Layer              | Technology                          | Purpose                                         |
|--------------------|-------------------------------------|--------------------------------------------------|
| **Frontend**       | React 19                            | Component-based UI framework                     |
| **Build Tool**     | Vite 8                              | Fast HMR dev server and production bundler       |
| **Routing**        | React Router DOM 7                  | Client-side page navigation                      |
| **Icons**          | Lucide React                        | Lightweight SVG icon library                     |
| **Styling**        | Vanilla CSS                         | Custom design system with glassmorphism          |
| **Backend**        | Flask 2.3                           | Python micro-framework for REST API              |
| **Auth**           | Flask-JWT-Extended                  | JWT token generation and validation              |
| **CORS**           | Flask-CORS                          | Cross-origin request handling                    |
| **Database**       | SQLite 3                            | Lightweight embedded relational database         |
| **ML Framework**   | scikit-learn 1.9                    | Random Forest Classifier training & inference    |
| **Data Processing**| Pandas, NumPy                       | Dataset generation and feature manipulation      |
| **Model Serialization** | Joblib                         | Model, scaler, and feature list persistence      |
| **Password Hashing** | Werkzeug                          | Secure bcrypt-based password hashing             |

---

## 🦠 Supported Diseases & Symptoms

DiagnostiX supports preliminary screening for **4 major disease categories**. Each disease has its own dedicated ML model with disease-specific symptoms.

### ❤️ Heart Disease

Evaluates cardiovascular risk based on physical metrics and cardiac-related symptoms.

| Symptom ID            | Symptom Name                              | Description                                                           |
|-----------------------|-------------------------------------------|-----------------------------------------------------------------------|
| `chest_pain`          | Chest Pain / Discomfort                   | Tightness, pressure, or squeezing pain in the chest                   |
| `shortness_of_breath` | Shortness of Breath (Dyspnea)             | Difficulty breathing during mild tasks                                |
| `palpitations`        | Heart Palpitations                        | Fast, fluttering, or pounding heartbeat                               |
| `dizziness`           | Dizziness or Lightheadedness              | Feeling lightheaded, unsteady, or faint                               |
| `fatigue_on_exertion` | Fatigue on Exertion                       | Unusual tiredness when walking or climbing stairs                     |
| `high_bp_history`     | History of High Blood Pressure            | Previously diagnosed with hypertension                                |

---

### 🩸 Diabetes

Evaluates metabolic risk using classic diabetic indicators and lifestyle symptoms.

| Symptom ID            | Symptom Name                              | Description                                                           |
|-----------------------|-------------------------------------------|-----------------------------------------------------------------------|
| `polyuria`            | Frequent Urination                        | Urinating much more often, especially waking at night                 |
| `polydipsia`          | Extreme Thirst                            | Feeling extremely thirsty all the time                                |
| `polyphagia`          | Excessive Hunger                          | Constant hunger even after eating normal portions                     |
| `sudden_weight_loss`  | Unexplained Weight Loss                   | Rapid weight loss without dieting                                     |
| `blurred_vision`      | Blurred Vision                            | Sudden or occasional visual blurriness                                |
| `delayed_healing`     | Slow Wound Healing                        | Cuts and sores taking weeks to heal                                   |
| `tingling_numbness`   | Tingling / Numbness                       | Pins-and-needles sensation in hands or feet                           |
| `fatigue`             | Chronic Fatigue                           | Persistent tiredness and weakness                                     |
| `dry_skin`            | Dry Skin / Dry Mouth                      | Extremely dry, itchy skin                                             |

---

### 🫘 Chronic Kidney Disease (CKD)

Evaluates renal function risk using kidney-specific observable symptoms.

| Symptom ID                    | Symptom Name                      | Description                                                           |
|-------------------------------|-----------------------------------|-----------------------------------------------------------------------|
| `fatigue`                     | Chronic Fatigue                   | Constant tiredness, weakness, or difficulty concentrating             |
| `edema`                       | Swelling (Edema)                  | Fluid buildup in ankles, feet, hands, or puffiness around eyes       |
| `foamy_urine`                 | Foamy Urine                       | Excessively bubbly, frothy, or foamy urine                           |
| `blood_in_urine`              | Blood in Urine                    | Reddish, pinkish, or dark brown urine                                |
| `urination_frequency_change`  | Urination Frequency Change        | Significantly more or less urination than usual                      |
| `nausea`                      | Frequent Nausea                   | Frequent nausea, upset stomach, or vomiting                          |
| `metallic_taste`              | Metallic Taste                    | Metallic taste in mouth or ammonia-smelling breath                   |
| `itchy_skin`                  | Persistent Itchy Skin             | Severe, persistent dry skin and widespread itching                   |

---

### 🫁 Liver Disease

Evaluates hepatic function risk using liver-specific clinical indicators.

| Symptom ID            | Symptom Name                              | Description                                                           |
|-----------------------|-------------------------------------------|-----------------------------------------------------------------------|
| `jaundice`            | Jaundice                                  | Yellowing of skin or whites of the eyes                               |
| `abdominal_swelling`  | Abdominal Swelling                        | Swelling, bloating, or fluid accumulation in the abdomen             |
| `edema_legs`          | Leg Swelling                              | Swelling in lower legs, ankles, or feet                              |
| `itchy_skin`          | Persistent Itchy Skin                     | Intense itching without a clear rash                                 |
| `dark_urine`          | Dark Urine                                | Dark orange, amber, or brownish urine                                |
| `fatigue`             | Severe Chronic Fatigue                    | Extreme tiredness that doesn't improve with rest                     |
| `nausea_appetite_loss` | Nausea / Appetite Loss                   | Loss of appetite, feeling full quickly, or constant nausea           |
| `easy_bruising`       | Easy Bruising                             | Bruising easily or minor cuts bleeding longer than usual             |

---

### Common Baseline Features (All Diseases)

Every assessment also requires these three physical metrics:

| Feature | Type     | Description                                      |
|---------|----------|--------------------------------------------------|
| `age`   | Integer  | Patient's age (18–120 years)                     |
| `sex`   | Binary   | Biological sex (1 = Male, 0 = Female)            |
| `bmi`   | Float    | Auto-calculated from height (cm) and weight (kg) |

---

## ⚙️ How It Works

### Step-by-Step User Workflow

```
┌──────────┐    ┌──────────────┐    ┌─────────────────┐    ┌─────────────┐
│  Sign Up │───►│  Select a    │───►│  Enter Vitals   │───►│  Select     │
│  / Login │    │  Disease     │    │  (Age, Sex,     │    │  Symptoms   │
│          │    │  Category    │    │   Height, Weight)│    │  (Drag/Click)│
└──────────┘    └──────────────┘    └─────────────────┘    └──────┬──────┘
                                                                  │
                                                                  ▼
┌──────────────┐    ┌──────────────────┐    ┌──────────────────────────────┐
│  View Past   │◄───│  Risk Report     │◄───│  ML Model Processes          │
│  History     │    │  (Gauge + Tips)  │    │  (Scale → Predict → Score)   │
└──────────────┘    └──────────────────┘    └──────────────────────────────┘
```

1. **Register / Login** — Create a secure account or log in. JWT tokens are issued for session management.
2. **Select Disease** — Choose from Heart Disease, Diabetes, Chronic Kidney Disease, or Liver Disease via tabbed selector.
3. **Enter Physical Metrics** — Input age, sex, height, and weight. BMI is auto-calculated with category badge.
4. **Select Symptoms** — Browse disease-specific symptom cards with plain-language descriptions. Drag-and-drop or click to select.
5. **Submit Assessment** — Data is sent to the Flask API. The corresponding ML model processes the input.
6. **View Results** — An animated risk gauge displays the probability percentage. Risk level (Low/Medium/High) and tailored medical recommendations are shown.
7. **Track History** — All past assessments are saved and viewable with full input details in a modal overlay.

---

## 🤖 ML Pipeline

### Model Architecture

Each of the 4 disease models follows the same training pipeline:

```
Raw Data (1000 samples)
        │
        ▼
  Feature Engineering
  (age, sex, bmi + disease-specific symptom binaries)
        │
        ▼
  Train/Test Split (80/20, stratified)
        │
        ▼
  StandardScaler (fit on train, transform test)
        │
        ▼
  Random Forest Classifier
  ├── n_estimators = 100
  ├── max_depth = 10
  └── random_state = 42
        │
        ▼
  Evaluation (accuracy + classification report)
        │
        ▼
  Serialization (joblib)
  ├── {disease}_model.pkl     → trained classifier
  ├── {disease}_scaler.pkl    → fitted StandardScaler
  └── {disease}_features.pkl  → ordered feature name list
```

### Training Data Generation

The training data is synthetically generated using weighted scoring functions. Each disease has a custom formula combining demographic factors and symptom weights:

- **Target labeling**: Binary classification (0 = No disease, 1 = Disease detected)
- **Decision boundary**: Samples above the median composite score are labeled positive
- **Symptom weighting**: Higher weights for more clinically significant symptoms (e.g., `chest_pain` = 4.0, `jaundice` = 6.5)

### Inference Pipeline

At prediction time:
1. Features are extracted in the **exact order** stored in `{disease}_features.pkl`
2. Input values are scaled using the **pre-fitted** `StandardScaler`
3. `model.predict()` returns the binary class label
4. `model.predict_proba()` returns the probability of disease (used as risk percentage)
5. Risk level is categorized:
   - `< 30%` → **Low**
   - `30% – 60%` → **Medium**
   - `> 60%` → **High**

### Re-training Models

To re-train all 4 models from scratch:

```bash
cd Backend
.\venv\Scripts\python.exe train_model.py
```

This regenerates all CSV datasets and `.pkl` model artifacts in the `models/` directory.

---

## 📡 API Reference

**Base URL:** `http://localhost:5001/api`

### Health Check

```
GET /api/health
```

**Response:**
```json
{
  "status": "healthy",
  "models_loaded": true,
  "loaded_diseases": ["heart", "diabetes", "kidney", "liver"]
}
```

---

### Register User

```
POST /api/register
Content-Type: application/json
```

**Body:**
```json
{
  "username": "john_doe",
  "password": "securePass123",
  "email": "john@example.com"
}
```

**Response (201):**
```json
{
  "message": "Registration successful",
  "username": "john_doe"
}
```

---

### Login

```
POST /api/login
Content-Type: application/json
```

**Body:**
```json
{
  "username": "john_doe",
  "password": "securePass123"
}
```

**Response (200):**
```json
{
  "message": "Login successful",
  "token": "eyJ0eXAiOiJKV1Qi...",
  "username": "john_doe"
}
```

---

### Predict Disease Risk

```
POST /api/predict
Content-Type: application/json
Authorization: Bearer <JWT_TOKEN>
```

**Body (Heart Disease example):**
```json
{
  "disease_type": "Heart Disease",
  "age": 55,
  "sex": 1,
  "bmi": 28.5,
  "chest_pain": 1,
  "shortness_of_breath": 1,
  "palpitations": 0,
  "dizziness": 0,
  "fatigue_on_exertion": 1,
  "high_bp_history": 1
}
```

**Response (200):**
```json
{
  "prediction": 1,
  "risk_percentage": 72.3,
  "risk_level": "High",
  "has_disease": true,
  "timestamp": "2026-07-09T19:30:00.000000",
  "disease_type": "Heart Disease"
}
```

---

### Get Prediction History

```
GET /api/history
Authorization: Bearer <JWT_TOKEN>
```

**Response (200):**
```json
{
  "history": [
    {
      "prediction": 1,
      "risk_percentage": 72.3,
      "risk_level": "High",
      "has_disease": true,
      "timestamp": "2026-07-09T19:30:00.000000",
      "disease_type": "Heart Disease",
      "inputs": { ... }
    }
  ]
}
```

---

## 🚀 Installation & Setup

### Prerequisites

- **Python** 3.9+ 
- **Node.js** 18+ and **npm**
- **Git**

### Clone the Repository

```bash
git clone https://github.com/your-username/DiagnostiX.git
cd DiagnostiX
```

### Backend Setup

1. Navigate to the backend directory:

```bash
cd Backend
```

2. Create and activate a virtual environment:

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. (Optional) Re-train ML models:

```bash
python train_model.py
```

5. Start the Flask server:

```bash
python app.py
```

The backend API will be available at:
```
http://localhost:5001
```

### Frontend Setup

1. Navigate to the frontend directory:

```bash
cd Frontend
```

2. Install dependencies:

```bash
npm install
```

3. Start the development server:

```bash
npm run dev
```

The frontend will be available at:
```
http://localhost:5173
```

---

## 📋 Usage Guide

1. Open `http://localhost:5173` in your browser
2. **Create an account** via the Sign Up page
3. **Log in** with your credentials
4. From the **Dashboard**, click **"Start Assessment"**
5. **Select a disease category** (Heart / Diabetes / Kidney / Liver)
6. **Enter your details**: Age, Sex, Height, Weight
7. **Select symptoms** by clicking or dragging symptom cards
8. Click **"Submit Assessment"** to get your risk report
9. View your **assessment history** anytime from the History page
10. Toggle between **English / Hindi** using the language switcher in the header

---

## ⚠️ Disclaimer

> This project is intended for **educational and informational purposes only**. The predictions generated by the machine learning models are based on synthetic training data and should **NOT** be considered professional medical advice, diagnosis, or treatment. Always consult a qualified healthcare professional for medical concerns.

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.
