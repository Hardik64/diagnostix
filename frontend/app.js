// DiagnostiX - Clean Modern JavaScript

// Medical Data
const MEDICAL_DATA = {
  diseases: {
    "Heart Disease": {
      symptoms: [
        "Chest pain",
        "Shortness of breath",
        "Fatigue",
        "Dizziness",
        "Rapid heartbeat",
        "Swollen ankles/feet",
        "High blood pressure",
        "High cholesterol",
        "Irregular heartbeat",
        "Nausea",
        "Sweating",
      ],
      description:
        "Cardiovascular diseases affecting the heart and blood vessels",
      prevention: "Regular exercise, healthy diet, no smoking, manage stress",
    },
    Diabetes: {
      symptoms: [
        "Frequent urination",
        "Excessive thirst",
        "Unexplained weight loss",
        "Fatigue",
        "Blurred vision",
        "Slow healing wounds",
        "Frequent infections",
        "Increased hunger",
        "Tingling in hands/feet",
        "High blood sugar",
      ],
      description:
        "Metabolic disorder characterized by high blood sugar levels",
      prevention: "Maintain healthy weight, exercise regularly, balanced diet",
    },
    "Respiratory Disease": {
      symptoms: [
        "Persistent cough",
        "Shortness of breath",
        "Wheezing",
        "Chest pain",
        "Excessive mucus production",
        "Rapid breathing",
        "Night sweats",
      ],
      description: "Conditions affecting the lungs and respiratory system",
      prevention:
        "Avoid smoking, reduce pollution exposure, exercise regularly",
    },
    "Infectious Disease": {
      symptoms: [
        "Fever",
        "Chills",
        "Fatigue",
        "Muscle aches",
        "Headache",
        "Nausea",
        "Vomiting",
        "Sore throat",
        "Runny nose",
        "Cough",
        "Rash",
      ],
      description: "Diseases caused by bacteria, viruses, fungi, or parasites",
      prevention: "Good hygiene, vaccinations, safe food practices",
    },
    "Kidney Disease": {
      symptoms: [
        "Fatigue",
        "Swollen ankles/feet",
        "Frequent urination",
        "Decreased urination",
        "Nausea",
        "Loss of appetite",
        "High blood pressure",
        "Itchy skin",
      ],
      description: "Progressive loss of kidney function over time",
      prevention: "Control diabetes and blood pressure, healthy diet",
    },
    Cancer: {
      symptoms: [
        "Unexplained weight loss",
        "Persistent fatigue",
        "Fever",
        "Pain",
        "Skin changes",
        "Persistent cough",
        "Unusual bleeding",
        "Lumps or masses",
      ],
      description:
        "Abnormal cell growth that can spread to other parts of the body",
      prevention: "Regular screenings, healthy lifestyle, avoid tobacco",
    },
  },

  symptomCategories: {
    "General Symptoms": [
      "Fatigue",
      "Fever",
      "Chills",
      "Weight loss",
      "Night sweats",
      "Loss of appetite",
      "Nausea",
      "Vomiting",
      "Headache",
      "Dizziness",
      "Muscle aches",
    ],
    Cardiovascular: [
      "Chest pain",
      "Shortness of breath",
      "Rapid heartbeat",
      "Irregular heartbeat",
      "Swollen ankles/feet",
      "High blood pressure",
      "Sweating",
    ],
    Respiratory: [
      "Persistent cough",
      "Shortness of breath",
      "Wheezing",
      "Excessive mucus production",
      "Rapid breathing",
    ],
    Gastrointestinal: [
      "Nausea",
      "Vomiting",
      "Loss of appetite",
      "Frequent infections",
    ],
    Urological: [
      "Frequent urination",
      "Decreased urination",
      "Unusual bleeding",
    ],
    Neurological: [
      "Headache",
      "Dizziness",
      "Tingling in hands/feet",
      "Blurred vision",
    ],
    "Skin & External": [
      "Skin changes",
      "Itchy skin",
      "Slow healing wounds",
      "Rash",
      "Lumps or masses",
    ],
    Metabolic: [
      "High blood sugar",
      "High cholesterol",
      "Excessive thirst",
      "Increased hunger",
      "Unexplained weight loss",
    ],
  },
};

// Application State
class DiagnostiXApp {
  constructor() {
    this.currentPage = "home";
    this.currentStep = 1;
    this.selectedSymptoms = new Set();
    this.healthData = {};
    this.predictions = [];
    this.isAuthenticated = false;

    this.init();
  }

  init() {
    console.log("🏥 DiagnostiX initializing...");

    // Check authentication
    this.checkAuthentication();

    // Set up event listeners
    this.setupEventListeners();

    // Initialize pages
    this.initializePages();

    // Show home page
    this.showPage("home");

    console.log("✅ DiagnostiX ready!");
  }

  checkAuthentication() {
    try {
      if (
        typeof requireAuth !== "undefined" &&
        typeof AuthUtils !== "undefined"
      ) {
        if (requireAuth()) {
          this.isAuthenticated = true;
          this.initializeUserInfo();
        }
      }
    } catch (error) {
      console.log("Authentication not available, continuing without auth");
    }
  }

  initializeUserInfo() {
    const userData = AuthUtils.getUserData();
    const userNameElement = document.getElementById("userName");

    if (userData && userData.name && userNameElement) {
      userNameElement.textContent = `Welcome, ${userData.name}`;
    }
  }

  setupEventListeners() {
    // Navigation links
    document.querySelectorAll(".nav-link").forEach((link) => {
      link.addEventListener("click", (e) => {
        e.preventDefault();
        const page = link.dataset.page;
        this.showPage(page);
      });
    });

    // Start assessment button
    const startBtn = document.getElementById("start-assessment");
    if (startBtn) {
      startBtn.addEventListener("click", () => {
        this.startAssessment();
      });
    }

    // Step navigation
    const nextToHealthBtn = document.getElementById("next-to-health");
    if (nextToHealthBtn) {
      nextToHealthBtn.addEventListener("click", () => {
        this.nextStep();
      });
    }

    // Symptom search
    const symptomSearch = document.getElementById("symptom-search");
    if (symptomSearch) {
      symptomSearch.addEventListener("input", (e) => {
        this.filterSymptoms(e.target.value);
      });
    }

    // Performance bars animation
    this.animatePerformanceBars();
  }

  initializePages() {
    this.populateSymptomCategories();
    this.populateDiseaseCards();

    // Initialize performance bars
    setTimeout(() => {
      this.animatePerformanceBars();
    }, 1000);
  }

  showPage(pageId) {
    console.log(`📄 Navigating to: ${pageId}`);

    // Hide all pages
    document.querySelectorAll(".page").forEach((page) => {
      page.classList.remove("active");
    });

    // Show target page
    const targetPage = document.getElementById(pageId);
    if (targetPage) {
      targetPage.classList.add("active");
      this.currentPage = pageId;

      // Update navigation
      this.updateNavigation(pageId);
    }
  }

  updateNavigation(activePageId) {
    document.querySelectorAll(".nav-link").forEach((link) => {
      link.classList.remove("active");
      if (link.dataset.page === activePageId) {
        link.classList.add("active");
      }
    });
  }

  startAssessment() {
    console.log("🔍 Starting health assessment...");

    // Reset assessment state
    this.selectedSymptoms.clear();
    this.healthData = {};
    this.currentStep = 1;

    // Show assessment page
    this.showPage("assessment");
    this.showStep(1);

    // Update UI
    this.updateSymptomCounter();
    this.updateProgress();

    this.showAlert("Starting your health assessment...", "info");
  }

  showStep(stepNumber) {
    // Hide all steps
    document.querySelectorAll(".assessment-step").forEach((step) => {
      step.classList.remove("active");
    });

    // Show target step
    const targetStep = document.getElementById(`step-${stepNumber}`);
    if (targetStep) {
      targetStep.classList.add("active");
      this.currentStep = stepNumber;

      // Update progress
      this.updateProgress();
      this.updateProgressSteps();
    }
  }

  updateProgress() {
    const progressFill = document.getElementById("progress-fill");
    if (progressFill) {
      const progress = (this.currentStep / 3) * 100;
      progressFill.style.width = `${progress}%`;
    }
  }

  updateProgressSteps() {
    document.querySelectorAll(".progress-step").forEach((step, index) => {
      step.classList.remove("active");
      if (index + 1 <= this.currentStep) {
        step.classList.add("active");
      }
    });
  }

  populateSymptomCategories() {
    const container = document.getElementById("symptom-categories");
    if (!container) return;

    container.innerHTML = "";

    Object.entries(MEDICAL_DATA.symptomCategories).forEach(
      ([category, symptoms]) => {
        const categoryElement = document.createElement("div");
        categoryElement.className = "symptom-category";

        categoryElement.innerHTML = `
                <div class="category-header">
                    <h3>${category}</h3>
                </div>
                <div class="symptoms-grid">
                    ${symptoms
                      .map((symptom) => this.createSymptomElement(symptom))
                      .join("")}
                </div>
            `;

        container.appendChild(categoryElement);
      }
    );
  }

  createSymptomElement(symptom) {
    const symptomId = this.sanitizeId(symptom);
    return `
            <div class="symptom-item" data-symptom="${symptom}">
                <input type="checkbox" id="${symptomId}" value="${symptom}">
                <label for="${symptomId}">${symptom}</label>
            </div>
        `;
  }

  sanitizeId(text) {
    return text.toLowerCase().replace(/[^a-z0-9]/g, "-");
  }

  filterSymptoms(searchTerm) {
    const term = searchTerm.toLowerCase();

    document.querySelectorAll(".symptom-category").forEach((category) => {
      const symptoms = category.querySelectorAll(".symptom-item");
      let hasVisibleSymptoms = false;

      symptoms.forEach((symptom) => {
        const label = symptom.querySelector("label").textContent.toLowerCase();
        if (label.includes(term)) {
          symptom.style.display = "flex";
          hasVisibleSymptoms = true;
        } else {
          symptom.style.display = "none";
        }
      });

      category.style.display = hasVisibleSymptoms ? "block" : "none";
    });
  }

  updateSymptomCounter() {
    const counter = document.getElementById("selected-count");
    const nextBtn = document.getElementById("next-to-health");

    if (counter) {
      counter.textContent = this.selectedSymptoms.size;
    }

    if (nextBtn) {
      nextBtn.disabled = this.selectedSymptoms.size === 0;
      if (this.selectedSymptoms.size > 0) {
        nextBtn.textContent = `Next: Health Profile (${this.selectedSymptoms.size} symptoms)`;
      } else {
        nextBtn.textContent = "Next: Health Profile";
      }
    }
  }

  nextStep() {
    if (this.currentStep === 1) {
      if (this.selectedSymptoms.size === 0) {
        this.showAlert(
          "Please select at least one symptom to continue.",
          "error"
        );
        return;
      }
      this.showStep(2);
      this.showAlert(
        "Great! Now add some health information for better accuracy.",
        "success"
      );
    }
  }

  collectHealthData() {
    const fields = [
      "age",
      "gender",
      "height",
      "weight",
      "bp-systolic",
      "bp-diastolic",
    ];

    fields.forEach((field) => {
      const element = document.getElementById(field);
      if (element && element.value) {
        this.healthData[field] = element.value;
      }
    });

    // Calculate BMI if height and weight available
    if (this.healthData.height && this.healthData.weight) {
      const heightM = parseFloat(this.healthData.height) / 100;
      const weight = parseFloat(this.healthData.weight);
      this.healthData.bmi = (weight / (heightM * heightM)).toFixed(1);
    }

    console.log("📊 Health data collected:", this.healthData);
  }

  async processResults() {
    console.log("🧠 Processing health assessment...");

    this.collectHealthData();
    this.showLoadingModal();

    try {
      // Try real API first if authenticated
      let predictions;
      if (this.isAuthenticated) {
        try {
          predictions = await this.callRealAPI();
        } catch (error) {
          console.log("API failed, using simulation:", error);
          predictions = null;
        }
      }

      // Fallback to simulation
      if (!predictions) {
        predictions = this.simulatePredictions();
      }

      this.predictions = predictions;

      setTimeout(() => {
        this.hideLoadingModal();
        this.displayResults();
        this.showStep(3);
        this.showAlert("Assessment completed successfully!", "success");
      }, 2000);
    } catch (error) {
      console.error("Processing error:", error);
      this.hideLoadingModal();
      this.showAlert("Error processing assessment. Please try again.", "error");
    }
  }

  async callRealAPI() {
    if (typeof AuthUtils === "undefined") {
      throw new Error("Authentication not available");
    }

    const token = AuthUtils.getToken();
    const response = await fetch("http://localhost:5000/api/predict", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify({
        symptoms: Array.from(this.selectedSymptoms),
        health_data: this.healthData,
      }),
    });

    if (!response.ok) {
      throw new Error(`API error: ${response.status}`);
    }

    const result = await response.json();
    return this.convertAPIResponse(result.predictions);
  }

  convertAPIResponse(apiPredictions) {
    return Object.entries(apiPredictions)
      .map(([disease, data]) => ({
        disease,
        probability: Math.round(
          (data.probability || data.percentage || 0) *
            (data.probability < 1 ? 100 : 1)
        ),
        riskLevel:
          data.risk_level || this.getRiskLevel((data.probability || 0) * 100),
        matchedSymptoms: data.matched_symptoms || [],
        confidence: 90,
        method: "Real AI Model",
      }))
      .sort((a, b) => b.probability - a.probability);
  }

  simulatePredictions() {
    const predictions = [];
    const symptomsArray = Array.from(this.selectedSymptoms);

    Object.entries(MEDICAL_DATA.diseases).forEach(
      ([diseaseName, diseaseInfo]) => {
        let score = 0;
        let matchedSymptoms = [];

        // Calculate symptom matches
        diseaseInfo.symptoms.forEach((symptom) => {
          if (symptomsArray.includes(symptom)) {
            score += 1;
            matchedSymptoms.push(symptom);
          }
        });

        // Apply health data modifiers
        this.applyHealthModifiers(diseaseName, score);

        // Calculate probability
        let probability = Math.min(
          (score / diseaseInfo.symptoms.length) * 100,
          95
        );

        // Add some randomization for realism
        probability += (Math.random() - 0.5) * 15;
        probability = Math.max(5, Math.min(90, probability));

        // Ensure minimum for matched symptoms
        if (matchedSymptoms.length > 0 && probability < 20) {
          probability = Math.max(20, probability);
        }

        predictions.push({
          disease: diseaseName,
          probability: Math.round(probability),
          riskLevel: this.getRiskLevel(probability),
          matchedSymptoms,
          confidence: Math.round(
            (matchedSymptoms.length / Math.max(symptomsArray.length, 1)) * 100
          ),
          method: "Simulation",
        });
      }
    );

    return predictions.sort((a, b) => b.probability - a.probability);
  }

  applyHealthModifiers(diseaseName, baseScore) {
    if (!this.healthData.age) return baseScore;

    const age = parseInt(this.healthData.age);

    if (diseaseName === "Heart Disease" && age > 45) baseScore += 0.5;
    if (diseaseName === "Diabetes" && age > 45) baseScore += 0.5;
    if (diseaseName === "Cancer" && age > 50) baseScore += 0.3;

    // BMI modifiers
    if (this.healthData.bmi) {
      const bmi = parseFloat(this.healthData.bmi);
      if (bmi > 30) {
        if (diseaseName === "Heart Disease") baseScore += 0.3;
        if (diseaseName === "Diabetes") baseScore += 0.4;
      }
    }

    return baseScore;
  }

  getRiskLevel(probability) {
    if (probability >= 60) return "high";
    if (probability >= 30) return "medium";
    return "low";
  }

  displayResults() {
    const container = document.getElementById("results-container");
    if (!container) return;

    if (this.predictions.length === 0) {
      container.innerHTML = `
                <div class="result-card">
                    <h3>No predictions available</h3>
                    <p>Unable to generate predictions. Please try again.</p>
                </div>
            `;
      return;
    }

    container.innerHTML = this.predictions
      .map((prediction) => this.createResultCard(prediction))
      .join("");

    // Animate probability bars
    setTimeout(() => {
      this.animateProbabilityBars();
    }, 200);
  }

  createResultCard(prediction) {
    const {
      disease,
      probability,
      riskLevel,
      matchedSymptoms,
      confidence,
      method,
    } = prediction;
    const diseaseInfo = MEDICAL_DATA.diseases[disease] || {};

    return `
            <div class="result-card ${riskLevel}-risk">
                <div class="result-header">
                    <h3 class="result-title">${disease}</h3>
                    <span class="risk-badge ${riskLevel}">${riskLevel.toUpperCase()} RISK</span>
                </div>

                <div class="probability-section">
                    <div class="probability-header">
                        <span>Likelihood Assessment</span>
                        <span class="probability-percent">${probability}%</span>
                    </div>
                    <div class="probability-bar">
                        <div class="probability-fill ${riskLevel}" style="width: 0%" data-width="${probability}%"></div>
                    </div>
                </div>

                <div class="result-description">
                    <p><strong>About:</strong> ${
                      diseaseInfo.description ||
                      "Medical information not available"
                    }</p>
                    ${
                      matchedSymptoms.length > 0
                        ? `<p><strong>Matching symptoms (${
                            matchedSymptoms.length
                          }):</strong> ${matchedSymptoms
                            .slice(0, 5)
                            .join(", ")}${
                            matchedSymptoms.length > 5
                              ? ` +${matchedSymptoms.length - 5} more`
                              : ""
                          }</p>`
                        : "<p><strong>Assessment based on:</strong> Risk factors and statistical correlations</p>"
                    }
                    <p><strong>Confidence:</strong> ${confidence}% • <strong>Method:</strong> ${method}</p>
                </div>

                <div class="recommendations">
                    <h4>🔍 Recommendations</h4>
                    <p>${this.getRecommendations(riskLevel, disease)}</p>
                    <p><strong>Prevention:</strong> ${
                      diseaseInfo.prevention || "Maintain healthy lifestyle"
                    }</p>
                    ${
                      riskLevel === "high"
                        ? `<button class="btn btn-primary" onclick="app.showConsultationInfo('${disease}')">
                            <i class="fas fa-user-md"></i> Consult Healthcare Provider
                        </button>`
                        : ""
                    }
                </div>
            </div>
        `;
  }

  getRecommendations(riskLevel, disease) {
    const recommendations = {
      high: `⚠️ High risk detected for ${disease}. Immediate consultation with a healthcare professional is strongly recommended for proper evaluation and testing.`,
      medium: `⚠️ Moderate risk factors for ${disease} identified. Consider scheduling a consultation with your doctor to discuss symptoms and preventive measures.`,
      low: `✅ Lower risk indicated for ${disease}. Continue healthy habits and monitor any changes. Regular check-ups remain important.`,
    };
    return recommendations[riskLevel];
  }

  showConsultationInfo(disease) {
    const modal = document.createElement("div");
    modal.className = "modal active";
    modal.innerHTML = `
            <div class="modal-content">
                <h3>🏥 Healthcare Consultation Recommended</h3>
                <p><strong>${disease}</strong> assessment indicates higher risk levels.</p>

                <div style="text-align: left; margin: 20px 0;">
                    <h4>📋 Prepare for your appointment:</h4>
                    <ul style="margin-left: 20px;">
                        <li>List of current symptoms and duration</li>
                        <li>Current medications and supplements</li>
                        <li>Family medical history</li>
                        <li>Recent health changes</li>
                        <li>This assessment report</li>
                    </ul>
                </div>

                <div style="margin-top: 20px;">
                    <button class="btn btn-primary" onclick="this.closest('.modal').remove()">Close</button>
                    <button class="btn btn-secondary" onclick="window.print()">Print Report</button>
                </div>
            </div>
        `;

    document.body.appendChild(modal);

    modal.addEventListener("click", (e) => {
      if (e.target === modal) {
        modal.remove();
      }
    });
  }

  animateProbabilityBars() {
    document.querySelectorAll(".probability-fill").forEach((bar) => {
      const width = bar.dataset.width;
      if (width) {
        setTimeout(() => {
          bar.style.width = width;
        }, 100);
      }
    });
  }

  animatePerformanceBars() {
    const bars = document.querySelectorAll(".performance-fill");
    bars.forEach((bar, index) => {
      setTimeout(() => {
        const accuracy = bar.dataset.accuracy;
        if (accuracy) {
          bar.style.width = `${accuracy}%`;
        }
      }, index * 200);
    });
  }

  populateDiseaseCards() {
    const container = document.getElementById("disease-grid");
    if (!container) return;

    container.innerHTML = Object.entries(MEDICAL_DATA.diseases)
      .map(
        ([name, info]) => `
            <div class="disease-card">
                <h3>${name}</h3>
                <p>${info.description}</p>
                <div style="margin-top: 15px;">
                    <strong>Common symptoms:</strong> ${info.symptoms
                      .slice(0, 4)
                      .join(", ")}${info.symptoms.length > 4 ? "..." : ""}
                </div>
                <div style="margin-top: 10px;">
                    <strong>Prevention:</strong> ${info.prevention}
                </div>
            </div>
        `
      )
      .join("");
  }

  showLoadingModal() {
    const modal = document.getElementById("loading-modal");
    if (modal) {
      modal.classList.add("active");

      // Animate loading text
      const texts = [
        "Analyzing your symptoms...",
        "Processing health data...",
        "Calculating risk factors...",
        "Generating predictions...",
        "Preparing recommendations...",
      ];

      let textIndex = 0;
      const loadingText = document.getElementById("loading-text");

      const textInterval = setInterval(() => {
        if (loadingText && textIndex < texts.length) {
          loadingText.textContent = texts[textIndex];
          textIndex++;
        }
      }, 600);

      modal.dataset.textInterval = textInterval;
    }
  }

  hideLoadingModal() {
    const modal = document.getElementById("loading-modal");
    if (modal) {
      modal.classList.remove("active");

      if (modal.dataset.textInterval) {
        clearInterval(modal.dataset.textInterval);
      }
    }
  }

  showAlert(message, type = "info", duration = 4000) {
    const container = document.getElementById("alert-container");
    if (!container) return;

    const alert = document.createElement("div");
    alert.className = `alert ${type}`;

    const icons = {
      success: "✅",
      error: "❌",
      warning: "⚠️",
      info: "ℹ️",
    };

    alert.innerHTML = `
            <span>${icons[type] || icons.info}</span>
            <span>${message}</span>
        `;

    container.appendChild(alert);

    setTimeout(() => {
      if (alert.parentNode) {
        alert.style.opacity = "0";
        setTimeout(() => alert.remove(), 300);
      }
    }, duration);
  }

  startNewAssessment() {
    // Reset all data
    this.selectedSymptoms.clear();
    this.healthData = {};
    this.predictions = [];

    // Clear form inputs
    document
      .querySelectorAll('input[type="checkbox"]')
      .forEach((cb) => (cb.checked = false));
    document
      .querySelectorAll('input[type="number"], input[type="text"], select')
      .forEach((input) => (input.value = ""));

    // Go back to home
    this.showPage("home");

    this.showAlert("Ready for a new assessment!", "success");
  }
}

// Global functions for compatibility
function showPage(pageId) {
  app.showPage(pageId);
}

function startAssessment() {
  app.startAssessment();
}

function goToPrevStep() {
  if (app.currentStep > 1) {
    app.showStep(app.currentStep - 1);
  }
}

function skipToResults() {
  app.processResults();
}

function processResults() {
  app.processResults();
}

function startNewAssessment() {
  app.startNewAssessment();
}

// Event delegation for symptom selection
document.addEventListener("change", (e) => {
  if (e.target.type === "checkbox" && e.target.closest(".symptom-item")) {
    const symptom = e.target.value;
    const item = e.target.closest(".symptom-item");

    if (e.target.checked) {
      app.selectedSymptoms.add(symptom);
      item.classList.add("selected");
    } else {
      app.selectedSymptoms.delete(symptom);
      item.classList.remove("selected");
    }

    app.updateSymptomCounter();
  }
});

// Initialize app when DOM is ready
document.addEventListener("DOMContentLoaded", () => {
  window.app = new DiagnostiXApp();
});

// Make app available globally
window.DiagnostiXApp = DiagnostiXApp;

console.log("🚀 DiagnostiX JavaScript loaded successfully!");
