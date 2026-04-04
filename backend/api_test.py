#!/usr/bin/env python3
"""
API Testing Script for SDG 3 Disease Predictor
Test all endpoints and functionality
"""

import requests
import json
import time
from datetime import datetime

class APITester:
    def __init__(self, base_url='http://localhost:5000'):
        self.base_url = base_url
        self.access_token = None
        self.test_user_data = {
            'name': 'Test User',
            'email': 'test@example.com',
            'password': 'testpass123',
            'age': 35,
            'gender': 'Female',
            'phone': '+1234567890'
        }

    def print_test_header(self, test_name):
        """Print formatted test header"""
        print(f"\n{'='*60}")
        print(f"🧪 Testing: {test_name}")
        print(f"{'='*60}")

    def print_response(self, response, description):
        """Print formatted API response"""
        print(f"\n📡 {description}")
        print(f"Status Code: {response.status_code}")
        try:
            print(f"Response: {json.dumps(response.json(), indent=2)}")
        except:
            print(f"Response: {response.text}")

    def test_health_check(self):
        """Test basic API health"""
        self.print_test_header("API Health Check")

        try:
            response = requests.get(f"{self.base_url}/")
            self.print_response(response, "Health Check")

            if response.status_code == 200:
                print("✅ API is running!")
                return True
            else:
                print("❌ API health check failed")
                return False
        except requests.exceptions.ConnectionError:
            print("❌ Cannot connect to API. Make sure the server is running.")
            return False

    def test_user_registration(self):
        """Test user registration endpoint"""
        self.print_test_header("User Registration")

        response = requests.post(
            f"{self.base_url}/api/auth/register",
            json=self.test_user_data,
            headers={'Content-Type': 'application/json'}
        )

        self.print_response(response, "User Registration")

        if response.status_code == 201:
            data = response.json()
            self.access_token = data.get('access_token')
            print("✅ User registration successful!")
            print(f"🔑 Access token received: {self.access_token[:20]}...")
            return True
        elif response.status_code == 400:
            print("⚠️  User might already exist, trying login...")
            return self.test_user_login()
        else:
            print("❌ User registration failed")
            return False

    def test_user_login(self):
        """Test user login endpoint"""
        self.print_test_header("User Login")

        login_data = {
            'email': self.test_user_data['email'],
            'password': self.test_user_data['password']
        }

        response = requests.post(
            f"{self.base_url}/api/auth/login",
            json=login_data,
            headers={'Content-Type': 'application/json'}
        )

        self.print_response(response, "User Login")

        if response.status_code == 200:
            data = response.json()
            self.access_token = data.get('access_token')
            print("✅ User login successful!")
            print(f"🔑 Access token received: {self.access_token[:20]}...")
            return True
        else:
            print("❌ User login failed")
            return False

    def test_symptoms_endpoint(self):
        """Test symptoms retrieval"""
        self.print_test_header("Get Symptoms")

        response = requests.get(f"{self.base_url}/api/symptoms")
        self.print_response(response, "Get All Symptoms")

        if response.status_code == 200:
            symptoms = response.json()
            print(f"✅ Retrieved {len(symptoms)} symptoms")
            return symptoms
        else:
            print("❌ Failed to retrieve symptoms")
            return []

    def test_diseases_endpoint(self):
        """Test diseases retrieval"""
        self.print_test_header("Get Diseases")

        response = requests.get(f"{self.base_url}/api/diseases")
        self.print_response(response, "Get All Diseases")

        if response.status_code == 200:
            diseases = response.json()
            print(f"✅ Retrieved {len(diseases)} diseases")
            return diseases
        else:
            print("❌ Failed to retrieve diseases")
            return []

    def test_health_data_storage(self):
        """Test health data storage"""
        self.print_test_header("Health Data Storage")

        if not self.access_token:
            print("❌ No access token available")
            return False

        health_data = {
            'height': 165.0,
            'weight': 68.5,
            'blood_pressure_systolic': 120,
            'blood_pressure_diastolic': 80,
            'cholesterol': 180,
            'blood_sugar': 95,
            'medical_history': 'No major medical issues'
        }

        response = requests.post(
            f"{self.base_url}/api/health-data",
            json=health_data,
            headers={
                'Content-Type': 'application/json',
                'Authorization': f'Bearer {self.access_token}'
            }
        )

        self.print_response(response, "Save Health Data")

        if response.status_code == 200:
            print("✅ Health data saved successfully!")
            return True
        else:
            print("❌ Failed to save health data")
            return False

    def test_disease_prediction(self):
        """Test disease prediction endpoint"""
        self.print_test_header("Disease Prediction")

        if not self.access_token:
            print("❌ No access token available")
            return False

        # Test symptoms for heart disease prediction
        prediction_data = {
            'symptoms': [
                'Chest pain',
                'Shortness of breath', 
                'Fatigue',
                'High blood pressure',
                'Age over 45'
            ],
            'health_data': {
                'age': 50,
                'height': 170,
                'weight': 75,
                'blood_pressure_systolic': 145,
                'blood_pressure_diastolic': 90,
                'cholesterol': 220
            }
        }

        response = requests.post(
            f"{self.base_url}/api/predict",
            json=prediction_data,
            headers={
                'Content-Type': 'application/json',
                'Authorization': f'Bearer {self.access_token}'
            }
        )

        self.print_response(response, "Disease Prediction")

        if response.status_code == 200:
            data = response.json()
            predictions = data.get('predictions', {})
            print("✅ Prediction successful!")

            # Show top predictions
            print("\n🎯 Top Predictions:")
            for disease, result in list(predictions.items())[:3]:
                percentage = result.get('percentage', 0)
                risk_level = result.get('risk_level', 'Unknown')
                print(f"   • {disease}: {percentage}% ({risk_level} risk)")

            return True
        else:
            print("❌ Prediction failed")
            return False

    def test_doctors_endpoint(self):
        """Test doctors retrieval"""
        self.print_test_header("Get Doctors")

        response = requests.get(f"{self.base_url}/api/doctors")
        self.print_response(response, "Get All Doctors")

        if response.status_code == 200:
            doctors = response.json()
            print(f"✅ Retrieved {len(doctors)} doctors")
            return doctors
        else:
            print("❌ Failed to retrieve doctors")
            return []

    def run_all_tests(self):
        """Run complete API test suite"""
        print("🚀 Starting SDG 3 Disease Predictor API Test Suite")
        print(f"🎯 Target URL: {self.base_url}")
        print(f"🕐 Started at: {datetime.now()}")

        test_results = {}

        # Test basic connectivity
        test_results['health_check'] = self.test_health_check()
        if not test_results['health_check']:
            print("\n❌ Cannot proceed with tests - API not accessible")
            return test_results

        # Test authentication
        test_results['registration'] = self.test_user_registration()

        # Test data retrieval endpoints
        test_results['symptoms'] = bool(self.test_symptoms_endpoint())
        test_results['diseases'] = bool(self.test_diseases_endpoint())
        test_results['doctors'] = bool(self.test_doctors_endpoint())

        # Test protected endpoints (require authentication)
        if self.access_token:
            test_results['health_data'] = self.test_health_data_storage()
            test_results['prediction'] = self.test_disease_prediction()
        else:
            print("\n⚠️  Skipping protected endpoint tests - no authentication")
            test_results['health_data'] = False
            test_results['prediction'] = False

        # Print summary
        self.print_test_summary(test_results)

        return test_results

    def print_test_summary(self, results):
        """Print test results summary"""
        print("\n" + "="*60)
        print("📊 TEST RESULTS SUMMARY")
        print("="*60)

        total_tests = len(results)
        passed_tests = sum(1 for result in results.values() if result)
        failed_tests = total_tests - passed_tests

        for test_name, result in results.items():
            status = "✅ PASS" if result else "❌ FAIL"
            print(f"{status} | {test_name.replace('_', ' ').title()}")

        print(f"\n📈 Results: {passed_tests}/{total_tests} tests passed")

        if passed_tests == total_tests:
            print("🎉 All tests passed! API is working correctly.")
        elif passed_tests > 0:
            print("⚠️  Some tests failed. Check the logs above.")
        else:
            print("❌ All tests failed. Check if the API server is running.")

        print("="*60)

def main():
    """Main testing function"""
    import argparse

    parser = argparse.ArgumentParser(description='Test SDG 3 Disease Predictor API')
    parser.add_argument('--url', default='http://localhost:5000', 
                       help='API base URL (default: http://localhost:5000)')
    parser.add_argument('--test', choices=['all', 'health', 'auth', 'predict'], 
                       default='all', help='Which tests to run')

    args = parser.parse_args()

    tester = APITester(args.url)

    if args.test == 'all':
        tester.run_all_tests()
    elif args.test == 'health':
        tester.test_health_check()
    elif args.test == 'auth':
        tester.test_user_registration()
    elif args.test == 'predict':
        if tester.test_user_registration():
            tester.test_disease_prediction()

if __name__ == '__main__':
    main()
