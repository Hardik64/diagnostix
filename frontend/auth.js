// SDG 3 Disease Predictor - Authentication JavaScript
// Integrates with Flask Backend API and Database

// Configuration
const CONFIG = {
    API_BASE_URL: 'http://localhost:5000/api',
    TOKEN_KEY: 'sdg3_auth_token',
    USER_KEY: 'sdg3_user_data',
    REMEMBER_KEY: 'sdg3_remember_me'
};

// Utility Functions
class AuthUtils {
    static showAlert(message, type = 'info') {
        const container = document.getElementById('alert-container');
        const alert = document.createElement('div');
        alert.className = `alert ${type}`;

        const icon = type === 'success' ? '✅' : type === 'error' ? '❌' : 'ℹ️';
        alert.innerHTML = `<i class="fas fa-${type === 'success' ? 'check-circle' : type === 'error' ? 'exclamation-circle' : 'info-circle'}"></i> ${message}`;

        container.appendChild(alert);

        // Auto-remove alert after 5 seconds
        setTimeout(() => {
            if (alert.parentNode) {
                alert.parentNode.removeChild(alert);
            }
        }, 5000);

        // Smooth scroll to alert
        alert.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }

    static clearAlerts() {
        const container = document.getElementById('alert-container');
        container.innerHTML = '';
    }

    static setLoading(buttonId, loaderId, isLoading = true) {
        const button = document.getElementById(buttonId);
        const loader = document.getElementById(loaderId);

        if (isLoading) {
            button.classList.add('loading');
            button.disabled = true;
            if (loader) loader.style.display = 'block';
        } else {
            button.classList.remove('loading');
            button.disabled = false;
            if (loader) loader.style.display = 'none';
        }
    }

    static validateEmail(email) {
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        return emailRegex.test(email);
    }

    static validatePassword(password) {
        return password.length >= 6;
    }

    static validateName(name) {
        return name.trim().length >= 2;
    }

    static validateAge(age) {
        const ageNum = parseInt(age);
        return ageNum >= 1 && ageNum <= 120;
    }

    static sanitizeInput(input) {
        return input.trim().replace(/[<>]/g, '');
    }

    // Token Management
    static saveToken(token) {
        localStorage.setItem(CONFIG.TOKEN_KEY, token);
    }

    static getToken() {
        return localStorage.getItem(CONFIG.TOKEN_KEY);
    }

    static removeToken() {
        localStorage.removeItem(CONFIG.TOKEN_KEY);
        localStorage.removeItem(CONFIG.USER_KEY);
    }

    static saveUserData(userData) {
        localStorage.setItem(CONFIG.USER_KEY, JSON.stringify(userData));
    }

    static getUserData() {
        const data = localStorage.getItem(CONFIG.USER_KEY);
        return data ? JSON.parse(data) : null;
    }

    static isLoggedIn() {
        const token = this.getToken();
        if (!token) return false;

        try {
            // Check if token is expired (basic check)
            const payload = JSON.parse(atob(token.split('.')[1]));
            return payload.exp > Date.now() / 1000;
        } catch (e) {
            return false;
        }
    }
}

// API Service
class APIService {
    static async makeRequest(endpoint, method = 'GET', data = null, requiresAuth = false) {
        const url = `${CONFIG.API_BASE_URL}${endpoint}`;

        const headers = {
            'Content-Type': 'application/json',
        };

        if (requiresAuth) {
            const token = AuthUtils.getToken();
            if (token) {
                headers['Authorization'] = `Bearer ${token}`;
            }
        }

        const config = {
            method,
            headers,
        };

        if (data) {
            config.body = JSON.stringify(data);
        }

        try {
            const response = await fetch(url, config);
            const result = await response.json();

            if (!response.ok) {
                throw new Error(result.message || `HTTP error! status: ${response.status}`);
            }

            return result;
        } catch (error) {
            console.error('API Request failed:', error);
            throw error;
        }
    }

    static async register(userData) {
        return await this.makeRequest('/auth/register', 'POST', userData);
    }

    static async login(credentials) {
        return await this.makeRequest('/auth/login', 'POST', credentials);
    }

    static async getUserProfile() {
        return await this.makeRequest('/user/profile', 'GET', null, true);
    }

    static async testConnection() {
        try {
            const response = await fetch(`${CONFIG.API_BASE_URL.replace('/api', '')}/`);
            return response.ok;
        } catch (error) {
            return false;
        }
    }
}

// Sign Up Handler
class SignUpHandler {
    constructor() {
        this.form = document.getElementById('signupForm');
        this.init();
    }

    init() {
        if (this.form) {
            this.form.addEventListener('submit', this.handleSubmit.bind(this));
            this.addFieldValidation();
        }

        // Check API connection on page load
        this.checkAPIConnection();
    }

    async checkAPIConnection() {
        const isConnected = await APIService.testConnection();
        if (!isConnected) {
            AuthUtils.showAlert('⚠️ Backend API is not running. Please start the Flask server (python run.py)', 'error');
        }
    }

    addFieldValidation() {
        // Real-time validation
        const emailField = document.getElementById('email');
        const passwordField = document.getElementById('password');
        const confirmPasswordField = document.getElementById('confirmPassword');

        if (emailField) {
            emailField.addEventListener('blur', () => {
                const email = emailField.value.trim();
                if (email && !AuthUtils.validateEmail(email)) {
                    this.showFieldError(emailField, 'Please enter a valid email address');
                } else {
                    this.clearFieldError(emailField);
                }
            });
        }

        if (confirmPasswordField) {
            confirmPasswordField.addEventListener('blur', () => {
                const password = passwordField.value;
                const confirmPassword = confirmPasswordField.value;

                if (confirmPassword && password !== confirmPassword) {
                    this.showFieldError(confirmPasswordField, 'Passwords do not match');
                } else {
                    this.clearFieldError(confirmPasswordField);
                }
            });
        }
    }

    showFieldError(field, message) {
        field.style.borderColor = 'var(--sdg-red)';

        // Remove existing error
        const existingError = field.parentNode.querySelector('.field-error');
        if (existingError) {
            existingError.remove();
        }

        // Add new error message
        const errorDiv = document.createElement('div');
        errorDiv.className = 'field-error';
        errorDiv.style.color = 'var(--sdg-red)';
        errorDiv.style.fontSize = '0.8rem';
        errorDiv.style.marginTop = '0.25rem';
        errorDiv.textContent = message;

        field.parentNode.appendChild(errorDiv);
    }

    clearFieldError(field) {
        field.style.borderColor = 'var(--gray-300)';
        const existingError = field.parentNode.querySelector('.field-error');
        if (existingError) {
            existingError.remove();
        }
    }

    validateForm(formData) {
        const errors = [];

        // Name validation
        if (!AuthUtils.validateName(formData.firstName)) {
            errors.push('First name must be at least 2 characters long');
        }

        if (!AuthUtils.validateName(formData.lastName)) {
            errors.push('Last name must be at least 2 characters long');
        }

        // Email validation
        if (!AuthUtils.validateEmail(formData.email)) {
            errors.push('Please enter a valid email address');
        }

        // Age validation
        if (!AuthUtils.validateAge(formData.age)) {
            errors.push('Age must be between 1 and 120');
        }

        // Password validation
        if (!AuthUtils.validatePassword(formData.password)) {
            errors.push('Password must be at least 6 characters long');
        }

        // Confirm password
        if (formData.password !== formData.confirmPassword) {
            errors.push('Passwords do not match');
        }

        // Terms acceptance
        if (!formData.terms) {
            errors.push('You must accept the Terms of Service and Privacy Policy');
        }

        return errors;
    }

    async handleSubmit(event) {
        event.preventDefault();

        AuthUtils.clearAlerts();
        AuthUtils.setLoading('signupBtn', 'signupLoader', true);

        try {
            // Collect form data
            const formData = {
                firstName: AuthUtils.sanitizeInput(document.getElementById('firstName').value),
                lastName: AuthUtils.sanitizeInput(document.getElementById('lastName').value),
                email: AuthUtils.sanitizeInput(document.getElementById('email').value.toLowerCase()),
                age: parseInt(document.getElementById('age').value),
                gender: document.getElementById('gender').value,
                phone: AuthUtils.sanitizeInput(document.getElementById('phone').value),
                password: document.getElementById('password').value,
                confirmPassword: document.getElementById('confirmPassword').value,
                terms: document.getElementById('terms').checked,
                healthData: document.getElementById('healthData').checked
            };

            // Validate form
            const validationErrors = this.validateForm(formData);
            if (validationErrors.length > 0) {
                AuthUtils.showAlert(validationErrors.join('<br>'), 'error');
                return;
            }

            // Prepare data for API
            const userData = {
                name: `${formData.firstName} ${formData.lastName}`,
                email: formData.email,
                password: formData.password,
                age: formData.age,
                gender: formData.gender,
                phone: formData.phone
            };

            // Call registration API
            AuthUtils.showAlert('Creating your account...', 'info');
            const response = await APIService.register(userData);

            if (response.access_token) {
                // Save token and user data
                AuthUtils.saveToken(response.access_token);
                AuthUtils.saveUserData(response.user);

                // Show success message
                AuthUtils.showAlert('🎉 Account created successfully! Redirecting to your dashboard...', 'success');

                // Redirect to main application after 2 seconds
                setTimeout(() => {
                    window.location.href = 'index.html';
                }, 2000);
            } else {
                throw new Error('Registration successful but no token received');
            }

        } catch (error) {
            console.error('Registration error:', error);
            let errorMessage = 'Registration failed. ';

            if (error.message.includes('Email already registered')) {
                errorMessage += 'This email is already registered. Please try signing in instead.';
            } else if (error.message.includes('Backend API is not running')) {
                errorMessage += 'Please start the backend server first (python run.py).';
            } else {
                errorMessage += error.message || 'Please try again later.';
            }

            AuthUtils.showAlert(errorMessage, 'error');
        } finally {
            AuthUtils.setLoading('signupBtn', 'signupLoader', false);
        }
    }
}

// Sign In Handler
class SignInHandler {
    constructor() {
        this.form = document.getElementById('signinForm');
        this.init();
    }

    init() {
        if (this.form) {
            this.form.addEventListener('submit', this.handleSubmit.bind(this));
        }

        // Check if user is already logged in
        if (AuthUtils.isLoggedIn()) {
            AuthUtils.showAlert('You are already logged in. Redirecting...', 'info');
            setTimeout(() => {
                window.location.href = 'index.html';
            }, 1500);
        }

        // Check API connection
        this.checkAPIConnection();
    }

    async checkAPIConnection() {
        const isConnected = await APIService.testConnection();
        if (!isConnected) {
            AuthUtils.showAlert('⚠️ Backend API is not running. Please start the Flask server (python run.py)', 'error');
        }
    }

    validateForm(formData) {
        const errors = [];

        if (!AuthUtils.validateEmail(formData.email)) {
            errors.push('Please enter a valid email address');
        }

        if (!formData.password.trim()) {
            errors.push('Password is required');
        }

        return errors;
    }

    async handleSubmit(event) {
        event.preventDefault();

        AuthUtils.clearAlerts();
        AuthUtils.setLoading('signinBtn', 'signinLoader', true);

        try {
            // Collect form data
            const formData = {
                email: AuthUtils.sanitizeInput(document.getElementById('email').value.toLowerCase()),
                password: document.getElementById('password').value,
                rememberMe: document.getElementById('rememberMe')?.checked || false
            };

            // Validate form
            const validationErrors = this.validateForm(formData);
            if (validationErrors.length > 0) {
                AuthUtils.showAlert(validationErrors.join('<br>'), 'error');
                return;
            }

            // Call login API
            AuthUtils.showAlert('Signing you in...', 'info');
            const response = await APIService.login({
                email: formData.email,
                password: formData.password
            });

            if (response.access_token) {
                // Save token and user data
                AuthUtils.saveToken(response.access_token);
                AuthUtils.saveUserData(response.user);

                // Handle remember me
                if (formData.rememberMe) {
                    localStorage.setItem(CONFIG.REMEMBER_KEY, 'true');
                }

                // Show success message
                const userName = response.user.name || 'User';
                AuthUtils.showAlert(`🎉 Welcome back, ${userName}! Redirecting to your dashboard...`, 'success');

                // Redirect to main application after 2 seconds
                setTimeout(() => {
                    window.location.href = 'index.html';
                }, 2000);
            } else {
                throw new Error('Login successful but no token received');
            }

        } catch (error) {
            console.error('Login error:', error);
            let errorMessage = 'Sign in failed. ';

            if (error.message.includes('Invalid credentials')) {
                errorMessage += 'Invalid email or password. Please try again.';
            } else if (error.message.includes('Backend API is not running')) {
                errorMessage += 'Please start the backend server first (python run.py).';
            } else {
                errorMessage += error.message || 'Please try again later.';
            }

            AuthUtils.showAlert(errorMessage, 'error');
        } finally {
            AuthUtils.setLoading('signinBtn', 'signinLoader', false);
        }
    }
}

// Password Visibility Toggle
function togglePassword(fieldId) {
    const field = document.getElementById(fieldId);
    const toggleBtn = field.parentNode.querySelector('.password-toggle i');

    if (field.type === 'password') {
        field.type = 'text';
        toggleBtn.className = 'fas fa-eye-slash';
    } else {
        field.type = 'password';
        toggleBtn.className = 'fas fa-eye';
    }
}

// Initialize on DOM load
document.addEventListener('DOMContentLoaded', function() {
    // Initialize appropriate handler based on current page
    if (document.getElementById('signupForm')) {
        new SignUpHandler();
    }

    if (document.getElementById('signinForm')) {
        new SignInHandler();
    }

    // Add form enhancement animations
    enhanceFormExperience();
});

// Form Experience Enhancements
function enhanceFormExperience() {
    // Add focus animations to form fields
    const formFields = document.querySelectorAll('input, select');
    formFields.forEach(field => {
        field.addEventListener('focus', function() {
            this.parentNode.classList.add('focused');
        });

        field.addEventListener('blur', function() {
            this.parentNode.classList.remove('focused');
            if (!this.value.trim()) {
                this.parentNode.classList.remove('filled');
            } else {
                this.parentNode.classList.add('filled');
            }
        });
    });

    // Add smooth animations for alerts
    const style = document.createElement('style');
    style.textContent = `
        .alert {
            animation: slideIn 0.3s ease-out;
        }

        @keyframes slideIn {
            from {
                transform: translateY(-20px);
                opacity: 0;
            }
            to {
                transform: translateY(0);
                opacity: 1;
            }
        }

        .form-group.focused .form-icon {
            color: var(--sdg-primary) !important;
            transform: scale(1.1);
        }

        .form-group.filled .form-icon {
            color: var(--health-green) !important;
        }

        .form-icon {
            transition: all 0.3s ease;
        }
    `;
    document.head.appendChild(style);
}

// Logout function (for use in main app)
function logout() {
    AuthUtils.removeToken();
    AuthUtils.showAlert('You have been logged out successfully.', 'info');
    setTimeout(() => {
        window.location.href = 'signin.html';
    }, 1500);
}

// Check authentication status (for use in main app)
function requireAuth() {
    if (!AuthUtils.isLoggedIn()) {
        AuthUtils.showAlert('Please sign in to access this feature.', 'error');
        setTimeout(() => {
            window.location.href = 'signin.html';
        }, 2000);
        return false;
    }
    return true;
}

// Export for use in other files
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        AuthUtils,
        APIService,
        logout,
        requireAuth
    };
}
