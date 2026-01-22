import requests

BASE_URL = "http://localhost:5000"

def create_user_api(name, email):
    response = requests.post(f"{BASE_URL}/api/users", json={
        "name": name,
        "email": email
    })
    return response.json()