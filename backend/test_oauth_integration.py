#!/usr/bin/env python3
"""
Script de testing para OAuth 2.0 y endpoints de API
"""
import requests
import json

BASE_URL = "http://localhost:8000"

def test_google_login_url():
    """Test 1: Obtener URL de Google"""
    print("\n" + "="*50)
    print("TEST 1: Obtener URL de Login de Google")
    print("="*50)
    response = requests.get(f"{BASE_URL}/auth/google/login")
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    data = response.json()
    assert "authorization_url" in data, "No authorization_url en la respuesta"
    assert "client_id=992730654575" in data["authorization_url"], "Client ID no encontrado en URL"
    print("✅ PASSED: URL de Google obtenida correctamente")
    print(f"   URL: {data['authorization_url'][:100]}...")

def test_register_user():
    """Test 2: Registrar nuevo usuario"""
    print("\n" + "="*50)
    print("TEST 2: Registrar Nuevo Usuario")
    print("="*50)
    user_data = {
        "username": f"testuser_{id({})}",
        "email": f"test_{id({})}@example.com",
        "password": "Test123!",
        "full_name": "Test User",
        "role": "estudiante"
    }
    response = requests.post(f"{BASE_URL}/register", json=user_data)
    assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
    data = response.json()
    assert "access_token" in data, "No access_token en la respuesta"
    assert data["user"]["role"] == "estudiante", "Rol no es estudiante"
    print("✅ PASSED: Usuario registrado correctamente")
    print(f"   Usuario: {data['user']['username']}")
    print(f"   Rol: {data['user']['role']}")
    return data["access_token"], data["user"]

def test_login():
    """Test 3: Login con credentials"""
    print("\n" + "="*50)
    print("TEST 3: Login Tradicional (Admin)")
    print("="*50)
    login_data = {
        "identifier": "anaranbl",
        "password": "Colombia123"
    }
    response = requests.post(f"{BASE_URL}/login", json=login_data)
    assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
    data = response.json()
    assert "access_token" in data, "No access_token"
    assert data["user"]["role"] == "admin", "User no es admin"
    print("✅ PASSED: Admin login exitoso")
    print(f"   Usuario: {data['user']['username']}")
    print(f"   Rol: {data['user']['role']}")
    return data["access_token"], data["user"]

def test_get_current_user(token):
    """Test 4: Obtener usuario actual"""
    print("\n" + "="*50)
    print("TEST 4: Obtener Usuario Actual")
    print("="*50)
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(f"{BASE_URL}/me?token={token}")
    assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
    data = response.json()
    assert "id" in data, "No id en respuesta"
    assert "role" in data, "No role en respuesta"
    print("✅ PASSED: Usuario actual obtenido")
    print(f"   ID: {data['id']}")
    print(f"   Usuario: {data['username']}")
    print(f"   Email: {data['email']}")
    print(f"   Rol: {data['role']}")

def test_authorize_teacher(admin_token):
    """Test 5: Admin autoriza profesor"""
    print("\n" + "="*50)
    print("TEST 5: Admin Autoriza Profesor")
    print("="*50)
    teacher_data = {
        "email": f"profesor_{id({})}@escuela.com",
        "full_name": "José García",
        "institution": "Escuela Central"
    }
    response = requests.post(
        f"{BASE_URL}/admin/authorize-teacher?token={admin_token}",
        json=teacher_data
    )
    assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
    data = response.json()
    assert "message" in data, "No message en respuesta"
    assert "Profesor autorizado" in data["message"], "Mensaje no correcto"
    print("✅ PASSED: Profesor autorizado")
    print(f"   Email: {data['email']}")
    print(f"   Mensaje: {data['message']}")
    return teacher_data["email"]

def test_list_authorized_teachers(admin_token):
    """Test 6: Listar profesores autorizados"""
    print("\n" + "="*50)
    print("TEST 6: Listar Profesores Autorizados")
    print("="*50)
    response = requests.get(f"{BASE_URL}/admin/authorized-teachers?token={admin_token}")
    assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
    data = response.json()
    assert "total" in data, "No total"
    assert "teachers" in data, "No teachers list"
    print("✅ PASSED: Lista de profesores obtenida")
    print(f"   Total de profesores autorizados: {data['total']}")
    if data['teachers']:
        print(f"   Primeros 3:")
        for teacher in data['teachers'][:3]:
            print(f"     - {teacher['email']} ({teacher['full_name']})")

def test_change_user_role(admin_token, user_id):
    """Test 7: Admin cambia rol de usuario"""
    print("\n" + "="*50)
    print("TEST 7: Admin Cambia Rol de Usuario")
    print("="*50)
    change_data = {
        "new_role": "profesor",
        "reason": "Fue contratado como docente"
    }
    response = requests.post(
        f"{BASE_URL}/admin/users/{user_id}/role?token={admin_token}",
        json=change_data
    )
    assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
    data = response.json()
    assert data["new_role"] == "profesor", "Rol no cambió a profesor"
    print("✅ PASSED: Rol cambiado correctamente")
    print(f"   Usuario: {data['username']}")
    print(f"   Rol anterior: {data['old_role']}")
    print(f"   Rol nuevo: {data['new_role']}")

def main():
    print("\n" + "🧪 "*25)
    print("TESTING OAUTH 2.0 - WE SPEAK API")
    print("🧪 "*25)
    
    try:
        # Test 1: Google OAuth URL
        test_google_login_url()
        
        # Test 2: Register
        token, user = test_register_user()
        
        # Test 3: Login
        admin_token, admin_user = test_login()
        
        # Test 4: Get current user
        test_get_current_user(admin_token)
        
        # Test 5: Authorize teacher
        teacher_email = test_authorize_teacher(admin_token)
        
        # Test 6: List authorized teachers
        test_list_authorized_teachers(admin_token)
        
        # Test 7: Change user role
        test_change_user_role(admin_token, user["id"])
        
        # Summary
        print("\n" + "="*50)
        print("✅ TODOS LOS TESTS PASARON EXITOSAMENTE")
        print("="*50)
        print("\nEndpoints validados:")
        print("  ✅ GET /auth/google/login")
        print("  ✅ POST /register")
        print("  ✅ POST /login")
        print("  ✅ GET /me")
        print("  ✅ POST /admin/authorize-teacher")
        print("  ✅ GET /admin/authorized-teachers")
        print("  ✅ POST /admin/users/{id}/role")
        print("\n🎉 OAuth 2.0 Backend completamente funcional!\n")
        
    except AssertionError as e:
        print(f"\n❌ TEST FAILED: {e}")
        return 1
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
