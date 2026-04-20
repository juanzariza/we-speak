import requests
import time

base_url = "http://localhost:8000"

# Wait for server to be ready
for _ in range(10):
    try:
        r = requests.get(base_url + "/")
        if r.status_code == 200:
            print("Server is up!", r.json())
            break
    except:
        time.sleep(1)
        
print("\n--- Registering User ---")
data = {
    "username": "testuser",
    "email": "test@wespeak.com",
    "password": "password123",
    "full_name": "Test User",
    "role": "profesor"
}
r = requests.post(base_url + "/register", json=data)
if r.status_code == 200:
    print("User Registered:", r.json()["user"])
else:
    print("Register failed:", r.text)

print("\n--- Getting Quizzes ---")
r = requests.get(base_url + "/quizzes")
quizzes = r.json()
print(f"Found {len(quizzes)} quizzes.")

if quizzes:
    quiz_id = quizzes[0]["id"]
    r = requests.get(base_url + f"/quizzes/{quiz_id}")
    quiz_data = r.json()
    print(f"\nQuestions for Quiz '{quiz_data['title']}':")
    for q in quiz_data["questions"]:
        print(f"Q: {q['question']}")
        print(f"Type: {q.get('question_type', 'Missing!')}")
        print(f"Options: {q['options']}")
        print("---")
