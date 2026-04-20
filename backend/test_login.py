import httpx

# Seed admin
response = httpx.post('http://127.0.0.1:8000/seed_admin')
print('Seed:', response.status_code, response.json())

# Login
response = httpx.post('http://127.0.0.1:8000/login', json={'identifier': 'anaranbl', 'password': 'Colombia123'})
print('Login:', response.status_code)
if response.status_code == 200:
    print('Success')
else:
    print(response.json())