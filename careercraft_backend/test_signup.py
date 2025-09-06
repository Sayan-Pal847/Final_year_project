"""
Test script for the signup endpoint
"""
import requests
import json

# Test data for signup
signup_data = {
    "name": "John Doe",
    "email": "john.doe@example.com",
    "password": "password123",
    "skills": ["Python", "FastAPI", "MongoDB"],
    "role": "developer"
}

# Test the signup endpoint
def test_signup():
    try:
        response = requests.post(
            "http://127.0.0.1:8000/auth/signup",
            json=signup_data,
            headers={"Content-Type": "application/json"}
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        
        if response.status_code == 200:
            print("✅ Signup successful!")
        else:
            print("❌ Signup failed!")
            
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to the server. Make sure FastAPI is running on http://127.0.0.1:8000")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    print("🧪 Testing signup endpoint...")
    print(f"📝 Test data: {json.dumps(signup_data, indent=2)}")
    print("-" * 50)
    test_signup()
