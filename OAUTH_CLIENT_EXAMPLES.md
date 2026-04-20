# Ejemplos de Integración - OAuth 2.0 en Cliente

Este archivo contiene ejemplos prácticos de cómo integrar OAuth 2.0 en diferentes clientes.

---

## 1. Frontend Web (React/Vite)

### 1.1 Componente de Login

```jsx
// screens/login_screen.jsx
import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';

export function LoginScreen() {
  const navigate = useNavigate();
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  // Al cargar la página, verifica si Google redirigió con token
  useEffect(() => {
    const params = new URLSearchParams(window.location.search);
    const token = params.get('token');
    const userJson = params.get('user');

    if (token && userJson) {
      try {
        const user = JSON.parse(decodeURIComponent(userJson));
        
        // Guardar en localStorage
        localStorage.setItem('access_token', token);
        localStorage.setItem('user', JSON.stringify(user));
        
        // Limpiar URL
        window.history.replaceState({}, document.title, window.location.pathname);
        
        // Redirigir según rol
        if (user.role === 'admin') {
          navigate('/admin-dashboard');
        } else if (user.role === 'profesor') {
          navigate('/teacher-dashboard');
        } else {
          navigate('/student-dashboard');
        }
      } catch (err) {
        setError('Error al procesar login: ' + err.message);
      }
    }
  }, [navigate]);

  const handleGoogleLogin = async () => {
    setLoading(true);
    setError(null);
    
    try {
      const response = await fetch('http://localhost:8000/auth/google/login');
      const { authorization_url } = await response.json();
      
      // Redirigir a Google
      window.location.href = authorization_url;
    } catch (err) {
      setError('Error al iniciar login con Google: ' + err.message);
      setLoading(false);
    }
  };

  const handleTraditionalLogin = async (username, password) => {
    setLoading(true);
    setError(null);
    
    try {
      const response = await fetch('http://localhost:8000/login', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          identifier: username,
          password: password
        })
      });
      
      if (response.ok) {
        const { access_token, user } = await response.json();
        localStorage.setItem('access_token', access_token);
        localStorage.setItem('user', JSON.stringify(user));
        
        if (user.role === 'admin') {
          navigate('/admin-dashboard');
        } else if (user.role === 'profesor') {
          navigate('/teacher-dashboard');
        } else {
          navigate('/student-dashboard');
        }
      } else {
        setError('Credenciales incorrectas');
      }
    } catch (err) {
      setError('Error en login: ' + err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="login-container">
      <h1>WE SPEAK - Login</h1>
      
      {error && <div className="error-message">{error}</div>}
      
      <button 
        onClick={handleGoogleLogin}
        disabled={loading}
        className="google-login-btn"
      >
        {loading ? 'Procesando...' : 'Login con Google'}
      </button>
      
      <div className="traditional-login">
        {/* Formulario de login tradicional */}
      </div>
    </div>
  );
}
```

### 1.2 Hook para Autenticación

```jsx
// hooks/useAuth.js
import { useEffect, useState } from 'react';

export function useAuth() {
  const [user, setUser] = useState(null);
  const [token, setToken] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const storedToken = localStorage.getItem('access_token');
    const storedUser = localStorage.getItem('user');
    
    if (storedToken && storedUser) {
      setToken(storedToken);
      setUser(JSON.parse(storedUser));
    }
    
    setLoading(false);
  }, []);

  const logout = () => {
    localStorage.removeItem('access_token');
    localStorage.removeItem('user');
    setToken(null);
    setUser(null);
  };

  const isAdmin = user?.role === 'admin';
  const isTeacher = user?.role === 'profesor';
  const isStudent = user?.role === 'estudiante';

  return {
    user,
    token,
    loading,
    isAdmin,
    isTeacher,
    isStudent,
    logout,
    isAuthenticated: !!token
  };
}
```

### 1.3 Protección de Rutas

```jsx
// components/ProtectedRoute.jsx
import { Navigate } from 'react-router-dom';
import { useAuth } from '../hooks/useAuth';

export function ProtectedRoute({ children, requiredRole = null }) {
  const { token, user, loading } = useAuth();

  if (loading) return <div>Cargando...</div>;
  
  if (!token) return <Navigate to="/login" />;
  
  if (requiredRole && user.role !== requiredRole) {
    return <Navigate to="/unauthorized" />;
  }

  return children;
}

// En App.jsx
<Routes>
  <Route path="/login" element={<LoginScreen />} />
  <Route path="/admin-dashboard" element={
    <ProtectedRoute requiredRole="admin">
      <AdminDashboard />
    </ProtectedRoute>
  } />
  <Route path="/teacher-dashboard" element={
    <ProtectedRoute requiredRole="profesor">
      <TeacherDashboard />
    </ProtectedRoute>
  } />
  <Route path="/student-dashboard" element={
    <ProtectedRoute>
      <StudentDashboard />
    </ProtectedRoute>
  } />
</Routes>
```

---

## 2. Admin Panel - Autorización de Profesores

```jsx
// screens/admin_screen.jsx
import React, { useState, useEffect } from 'react';
import { useAuth } from '../hooks/useAuth';

export function AdminTeacherManagement() {
  const { token } = useAuth();
  const [teachers, setTeachers] = useState([]);
  const [loading, setLoading] = useState(false);
  const [newTeacher, setNewTeacher] = useState({
    email: '',
    full_name: '',
    institution: ''
  });

  // Cargar lista de profesores autorizados
  const loadTeachers = async () => {
    setLoading(true);
    try {
      const response = await fetch(
        `http://localhost:8000/admin/authorized-teachers?token=${token}`
      );
      const data = await response.json();
      setTeachers(data.teachers || []);
    } catch (error) {
      console.error('Error cargando profesores:', error);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadTeachers();
  }, [token]);

  const handleAuthorizeTeacher = async (e) => {
    e.preventDefault();
    
    try {
      const response = await fetch(
        `http://localhost:8000/admin/authorize-teacher?token=${token}`,
        {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(newTeacher)
        }
      );
      
      if (response.ok) {
        alert('Profesor autorizado exitosamente');
        setNewTeacher({ email: '', full_name: '', institution: '' });
        loadTeachers();
      } else {
        const error = await response.json();
        alert('Error: ' + error.detail);
      }
    } catch (error) {
      alert('Error al autorizar profesor: ' + error.message);
    }
  };

  const handleRemoveTeacher = async (teacherId) => {
    if (!window.confirm('¿Eliminar esta autorización?')) return;
    
    try {
      const response = await fetch(
        `http://localhost:8000/admin/authorized-teachers/${teacherId}?token=${token}`,
        { method: 'DELETE' }
      );
      
      if (response.ok) {
        alert('Autorización eliminada');
        loadTeachers();
      }
    } catch (error) {
      alert('Error al eliminar: ' + error.message);
    }
  };

  return (
    <div className="admin-panel">
      <h2>Gestionar Profesores Autorizados</h2>
      
      <form onSubmit={handleAuthorizeTeacher} className="teacher-form">
        <input
          type="email"
          placeholder="Email del profesor"
          value={newTeacher.email}
          onChange={(e) => setNewTeacher({...newTeacher, email: e.target.value})}
          required
        />
        <input
          type="text"
          placeholder="Nombre completo"
          value={newTeacher.full_name}
          onChange={(e) => setNewTeacher({...newTeacher, full_name: e.target.value})}
        />
        <input
          type="text"
          placeholder="Institución"
          value={newTeacher.institution}
          onChange={(e) => setNewTeacher({...newTeacher, institution: e.target.value})}
        />
        <button type="submit">Autorizar Profesor</button>
      </form>

      <div className="teachers-list">
        <h3>Profesores Autorizados ({teachers.length})</h3>
        {loading ? (
          <p>Cargando...</p>
        ) : (
          <table>
            <thead>
              <tr>
                <th>Email</th>
                <th>Nombre</th>
                <th>Institución</th>
                <th>Fecha</th>
                <th>Acción</th>
              </tr>
            </thead>
            <tbody>
              {teachers.map(teacher => (
                <tr key={teacher.id}>
                  <td>{teacher.email}</td>
                  <td>{teacher.full_name}</td>
                  <td>{teacher.institution}</td>
                  <td>{new Date(teacher.authorized_at).toLocaleDateString()}</td>
                  <td>
                    <button 
                      onClick={() => handleRemoveTeacher(teacher.id)}
                      className="delete-btn"
                    >
                      Eliminar
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>
    </div>
  );
}
```

---

## 3. Cliente Desktop (Python + Kivy)

### 3.1 Pantalla de Login

```python
# screens/login_screen.py
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window
from kivy.uix.popup import Popup
from kivy.uix.image import Image
from kivy.garden.webview import WebView
import webbrowser
import json
import requests
from urllib.parse import urlparse, parse_qs
import threading

class LoginScreen(BoxLayout):
    def __init__(self, app, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.app = app
        self.backend_url = 'http://localhost:8000'
        
        # Title
        title = Label(
            text='WE SPEAK\nLogin',
            size_hint_y=0.3,
            font_size='28sp'
        )
        self.add_widget(title)
        
        # Google Login Button
        google_btn = Button(
            text='Login con Google',
            size_hint_y=0.2,
            background_color=(0.8, 0.2, 0.2, 1)
        )
        google_btn.bind(on_press=self.start_google_login)
        self.add_widget(google_btn)
        
        # Traditional Login Button
        traditional_btn = Button(
            text='Login Tradicional',
            size_hint_y=0.2
        )
        traditional_btn.bind(on_press=self.show_traditional_login)
        self.add_widget(traditional_btn)
        
        # Status Label
        self.status_label = Label(
            text='',
            size_hint_y=0.3,
            color=(0.5, 0.5, 0.5, 1)
        )
        self.add_widget(self.status_label)

    def start_google_login(self, instance):
        """Inicia el flujo de login con Google"""
        self.status_label.text = 'Obteniendo URL de Google...'
        
        def fetch_auth_url():
            try:
                response = requests.get(f'{self.backend_url}/auth/google/login')
                data = response.json()
                auth_url = data['authorization_url']
                
                # Abrir navegador
                webbrowser.open(auth_url)
                
                self.status_label.text = 'Abre tu navegador para completar el login'
                
                # Esperar callback (en producción, usar un servidor local para recibir callback)
                self._wait_for_oauth_callback()
            except Exception as e:
                self.status_label.text = f'Error: {str(e)}'

        thread = threading.Thread(target=fetch_auth_url)
        thread.daemon = True
        thread.start()

    def _wait_for_oauth_callback(self):
        """
        En producción, deberías:
        1. Usar un servidor local para recibir el callback de Google
        2. O usar google-auth para Android/iOS
        3. O implementar un middleware que maneje el callback
        
        Para ahora, es un placeholder que espera entrada manual del token
        """
        pass

    def show_traditional_login(self, instance):
        """Muestra pantalla de login tradicional"""
        self.app.show_traditional_login_screen()
```

### 3.2 API Helper

```python
# services/auth_service.py
import requests
import json
from kivy.storage.jsonstore import JsonStore

class AuthService:
    def __init__(self, backend_url='http://localhost:8000'):
        self.backend_url = backend_url
        self.storage = JsonStore('auth.json')
        self.token = self.load_token()
    
    def save_token(self, token, user_data):
        """Guarda token y datos del usuario"""
        self.token = token
        self.storage.put(
            'auth',
            token=token,
            user=json.dumps(user_data)
        )
    
    def load_token(self):
        """Carga token guardado"""
        if self.storage.exists('auth'):
            return self.storage.get('auth')['token']
        return None
    
    def get_current_user(self):
        """Obtiene datos del usuario actual"""
        if not self.token:
            return None
        
        try:
            response = requests.get(
                f'{self.backend_url}/me',
                params={'token': self.token}
            )
            return response.json()
        except:
            return None
    
    def logout(self):
        """Cierra sesión"""
        self.token = None
        self.storage.delete('auth')
    
    def is_authenticated(self):
        """Verifica si está autenticado"""
        return self.token is not None
    
    def authorize_teacher(self, email, full_name, institution):
        """Admin autoriza un profesor"""
        try:
            response = requests.post(
                f'{self.backend_url}/admin/authorize-teacher',
                params={'token': self.token},
                json={
                    'email': email,
                    'full_name': full_name,
                    'institution': institution
                }
            )
            return response.json()
        except Exception as e:
            return {'error': str(e)}
```

---

## 4. Testing

### 4.1 Test del Callback de OAuth

```python
# test_oauth.py
import requests
import json

BASE_URL = 'http://localhost:8000'

def test_google_login_url():
    """Obtiene URL de login"""
    response = requests.get(f'{BASE_URL}/auth/google/login')
    assert response.status_code == 200
    data = response.json()
    assert 'authorization_url' in data
    print("✓ URL de login obtenida correctamente")

def test_get_current_user():
    """Obtiene usuario actual (requiere token válido)"""
    # Crear usuario de prueba primero
    token = "tu_token_jwt_aqui"
    
    response = requests.get(
        f'{BASE_URL}/me',
        params={'token': token}
    )
    
    if response.status_code == 200:
        user = response.json()
        assert 'id' in user
        assert 'role' in user
        print("✓ Usuario obtenido correctamente")
    else:
        print("✗ Error al obtener usuario:", response.json())

def test_authorize_teacher():
    """Autoriza un profesor (requiere token de admin)"""
    admin_token = "tu_token_admin_aqui"
    
    response = requests.post(
        f'{BASE_URL}/admin/authorize-teacher',
        params={'token': admin_token},
        json={
            'email': 'profesor@test.com',
            'full_name': 'Prof. Test',
            'institution': 'Test School'
        }
    )
    
    if response.status_code == 200:
        result = response.json()
        assert 'email' in result
        print("✓ Profesor autorizado correctamente")
    else:
        print("✗ Error al autorizar profesor:", response.json())

if __name__ == '__main__':
    test_google_login_url()
    # test_get_current_user()
    # test_authorize_teacher()
```

---

## 5. Variables de Entorno por Plataforma

### Web Frontend (.env)
```
VITE_API_URL=http://localhost:8000
VITE_FRONTEND_URL=http://localhost:5173
```

### Desktop/Mobile (Config)
```
BACKEND_URL = http://localhost:8000
GOOGLE_CLIENT_ID = 992730654575-8vclf9jjg2ro23dlkl4up00ege6eeesv.apps.googleusercontent.com
```

---

## 6. Flujos de Trabajo Completos

### Flujo 1: Nuevo Profesor Registrándose

```
1. Profesor abre app
2. Clicks "Login con Google"
3. System muestra browser con Google OAuth
4. Profesor se autentica
5. Google redirige a callback
6. Backend:
   - Verifica email en AuthorizedTeacher
   - Deteccion rol = "profesor"
   - Crea usuario con rol profesor
7. Backend redirige a frontend con token
8. Frontend guarda token y redirige a /teacher-dashboard
9. Profesor accede a panel de profesor
```

### Flujo 2: Admin Autoriza Nuevo Profesor

```
1. Admin abre admin-panel
2. Admin clicks "Agregar Profesor"
3. Admin ingresa email: profesor.nuevo@escuela.com
4. System calls POST /admin/authorize-teacher
5. Email se agrega a AuthorizedTeacher
6. Profesor ahora puede registrarse y se le asigna rol "profesor"
```

### Flujo 3: Estudiante se Vuelve Profesor

```
1. Admin abre admin-panel
2. Admin busca estudiante por nombre/email
3. Admin clicks "Cambiar Rol"
4. Admin selecciona "Profesor"
5. System calls POST /admin/users/{id}/role
6. Rol cambia de "estudiante" a "profesor"
7. Próximo login: usuario ve opciones de profesor
```

