# Guía de Configuración OAuth 2.0 - WE SPEAK App

## Resumen
Este documento explica cómo configurar y usar OAuth 2.0 de Google para autenticar usuarios con tres roles diferentes: **Admin**, **Profesor** y **Estudiante**.

---

## 1. Configuración del Backend

### 1.1 Variables de Entorno (.env)

El archivo `backend/.env` ya contiene las credenciales de Google. Verifica que tenga:

```env
GOOGLE_CLIENT_ID=992730654575-8vclf9jjg2ro23dlkl4up00ege6eeesv.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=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
GOOGLE_REDIRECT_URI=http://localhost:8000/auth/google/callback
FRONTEND_URL=http://localhost:5173
```

> **IMPORTANTE**: Estas credenciales son para desarrollo local. Para producción, debes:
> 1. Crear un nuevo proyecto en Google Cloud Console
> 2. Generar nuevas credenciales OAuth 2.0
> 3. Actualizar las variables de entorno

### 1.2 Iniciar el Backend

```bash
cd backend
# Instalar dependencias
pip install -r requirements.txt

# Ejecutar el servidor
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

---

## 2. Asignación Automática de Roles

### 2.1 Lógica de Roles en el Callback de Google

Cuando un usuario se registra por OAuth 2.0, el sistema asigna automáticamente un rol:

| Email | Rol Asignado |
|-------|-------------|
| `alnaranjo54@soy.sena.edu.co` | **Admin** |
| Email autorizado en `AuthorizedTeacher` | **Profesor** |
| Cualquier otro email | **Estudiante** |

### 2.2 Flujo de OAuth 2.0

```
1. Cliente solicita: GET /auth/google/login
   ↓
2. Backend devuelve URL de Google con state CSRF
   ↓
3. Usuario se autentica en Google
   ↓
4. Google redirige a: /auth/google/callback?code=XXX&state=YYY
   ↓
5. Backend intercambia code por access_token
   ↓
6. Backend obtiene datos del usuario desde Google
   ↓
7. Backend busca/crea usuario y asigna rol
   ↓
8. Backend genera JWT y redirige al frontend con token
   ↓
9. Frontend guarda token en localStorage
```

---

## 3. Endpoints de API

### 3.1 Autenticación OAuth

#### `GET /auth/google/login`
Obtiene la URL de autorización de Google para redirigir al usuario.

**Respuesta:**
```json
{
  "authorization_url": "https://accounts.google.com/o/oauth2/v2/auth?client_id=...&state=..."
}
```

#### `GET /auth/google/callback`
Callback de Google (se ejecuta automáticamente). 

**Query Params:**
- `code`: Código de autorización
- `state`: Token CSRF
- `error`: (opcional) Código de error

**Redirección:**
```
http://localhost:5173?token=JWT_TOKEN&user=USER_JSON
```

### 3.2 Usuario Actual

#### `GET /me?token=JWT_TOKEN`
Obtiene la información del usuario autenticado.

**Respuesta:**
```json
{
  "id": 1,
  "username": "anaranbl",
  "email": "alnaranjo54@soy.sena.edu.co",
  "full_name": "Ana Lucia Naranjo",
  "role": "admin",
  "level": 1,
  "xp": 0,
  "streak_days": 0,
  "oauth_provider": "google"
}
```

### 3.3 Administración (Solo Admin)

#### `POST /admin/authorize-teacher?token=JWT_TOKEN`
Autoriza a un profesor a registrarse como 'profesor'.

**Body (JSON):**
```json
{
  "email": "profesor@ejemplo.com",
  "full_name": "Juan Pérez",
  "institution": "Colegio Los Andes"
}
```

**Respuesta:**
```json
{
  "message": "Profesor autorizado exitosamente",
  "email": "profesor@ejemplo.com",
  "authorized_at": "2024-04-09T12:30:45.123456"
}
```

#### `GET /admin/authorized-teachers?token=JWT_TOKEN`
Lista todos los profesores autorizados.

**Respuesta:**
```json
{
  "total": 2,
  "teachers": [
    {
      "id": 1,
      "email": "profesor1@ejemplo.com",
      "full_name": "Juan Pérez",
      "institution": "Colegio Los Andes",
      "authorized_at": "2024-04-09T12:30:45.123456",
      "authorized_by": 1
    }
  ]
}
```

#### `DELETE /admin/authorized-teachers/{teacher_id}?token=JWT_TOKEN`
Elimina un profesor de la lista de autorizados.

**Respuesta:**
```json
{
  "message": "Autorización eliminada para profesor@ejemplo.com",
  "email": "profesor@ejemplo.com"
}
```

#### `POST /admin/users/{user_id}/role?token=JWT_TOKEN`
Cambia el rol de un usuario.

**Body (JSON):**
```json
{
  "new_role": "profesor",
  "reason": "Fue contratado como docente"
}
```

**Respuesta:**
```json
{
  "message": "Rol actualizado exitosamente",
  "user_id": 5,
  "username": "juan.molina",
  "old_role": "estudiante",
  "new_role": "profesor"
}
```

---

## 4. Configuración del Cliente (Desktop)

### 4.1 Flujo de Login con Google

#### Paso 1: Obtener URL de Autorización
```javascript
const response = await fetch('http://localhost:8000/auth/google/login');
const { authorization_url } = await response.json();
window.location.href = authorization_url; // Redirigir a Google
```

#### Paso 2: Google Redirige de Vuelta
Después de que el usuario se autentica en Google, el navegador es redirigido a:
```
http://localhost:5173?token=JWT_TOKEN&user=USER_JSON
```

#### Paso 3: Capturar Token
```javascript
// En el componente de login del frontend
const params = new URLSearchParams(window.location.search);
const token = params.get('token');
const userJson = params.get('user');

if (token) {
  // Guardar token en localStorage
  localStorage.setItem('access_token', token);
  const user = JSON.parse(decodeURIComponent(userJson));
  localStorage.setItem('user', JSON.stringify(user));
  
  // Redirigir al dashboard según el rol
  if (user.role === 'admin') window.location.href = '/admin-dashboard';
  else if (user.role === 'profesor') window.location.href = '/teacher-dashboard';
  else window.location.href = '/student-dashboard';
}
```

### 4.2 Usar Token en Requests
```javascript
const token = localStorage.getItem('access_token');

fetch('http://localhost:8000/me?token=' + token)
  .then(res => res.json())
  .then(user => console.log(user));
```

---

## 5. Flujo Del Admin Para Autorizar Profesores

### Paso 1: Admin Inicia Sesión
- Admin se autentica automáticamente por su email hardcodeado

### Paso 2: Admin Accede a Panel de Control
- URL: `/admin-dashboard` o similar
- Panel muestra lista de profesores autorizados
- Admin tiene botón para "Agregar Profesor"

### Paso 3: Admin Autoriza Profesores
```javascript
const email = "nuevo.profesor@escuela.com";
const fullName = "María García";
const institution = "Escuela Primaria #5";

const response = await fetch('http://localhost:8000/admin/authorize-teacher?token=' + token, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    email: email,
    full_name: fullName,
    institution: institution
  })
});

const result = await response.json();
console.log(result.message); // "Profesor autorizado exitosamente"
```

### Paso 4: Profesor Intenta Registrarse
- Profesor abre la app
- Hace clic en "Login con Google"
- Se autentica con su email autorizado
- Sistema detecta que está en `AuthorizedTeacher`
- Rol asignado automáticamente: **Profesor**

---

## 6. Cambiar Rol de un Usuario (Admin)

Si necesitas cambiar el rol de alguien que ya está registrado:

```javascript
const userId = 5;
const newRole = "profesor"; // o "admin" o "estudiante"
const reason = "Fue contratado como docente";

const response = await fetch(
  `http://localhost:8000/admin/users/${userId}/role?token=` + token,
  {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      new_role: newRole,
      reason: reason
    })
  }
);

const result = await response.json();
console.log(result); // Confirmación del cambio
```

---

## 7. Base de Datos - Nuevas Tablas

### `authorized_teachers`
Almacena los profesores autorizados.

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `id` | Integer | PK |
| `email` | String | Email del profesor |
| `full_name` | String | Nombre completo |
| `institution` | String | Institución |
| `authorized_at` | DateTime | Fecha de autorización |
| `authorized_by_admin` | Integer | FK a Users (admin que autorizó) |

### `role_change_logs`
Registro de auditoría de cambios de rol.

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `id` | Integer | PK |
| `user_id` | Integer | FK a Users |
| `old_role` | String | Rol anterior |
| `new_role` | String | Rol nuevo |
| `changed_by_admin` | Integer | FK a Users (admin) |
| `changed_at` | DateTime | Fecha del cambio |
| `reason` | String | Motivo del cambio |

---

## 8. Validación de Seguridad

### ✅ CSRF Protection
- Token `state` aleatorio en cada login
- Validado antes de intercambio de código

### ✅ JWT Security
- Token contiene: `user_id` + fecha de expiración
- Secret key en variable de entorno
- Algoritmo: HS256

### ✅ Role-Based Access Control (RBAC)
- Solo admin puede:
  - Autorizar profesores
  - Cambiar roles de usuarios
  - Ver lista de profesores autorizados

### ✅ Password Hashing
- Contraseñas hasheadas con bcrypt
- OAuth users: sin contraseña (None)

---

## 9. Solución de Problemas

### Error: "Google OAuth no configurado"
- **Causa**: `GOOGLE_CLIENT_ID` vacío en .env
- **Solución**: Verifica que el .env tenga las variables correctas

### Error: "Token inválido"
- **Causa**: Token expirado o mal formado
- **Solución**: Limpia localStorage y vuelve a hacer login

### Error: "Solo administradores pueden..."
- **Causa**: Usuario no es admin
- **Solución**: Solo el admin puede autorizar profesores. Cambia el rol del usuario primero.

### Profesor no aparece como "profesor"
- **Causa**: Email no está en la lista de autorizados
- **Solución**: Admin debe autorizar el email antes de que el profesor se registre

---

## 10. Próximos Pasos

1. **Frontend**: Crear componentes de login con Google
2. **Desktop App**: Integrar flujo OAuth en pantalla de login
3. **Mobile App**: Usar Google Sign-In SDK para Kivy/Android
4. **Producción**: 
   - Cambiar credenciales de Google a producción
   - Usar HTTPS en `GOOGLE_REDIRECT_URI`
   - Implementar refresh tokens para login persistente

---

## Contacto y Soporte

Para cambios o mejoras en la configuración OAuth, actualiza:
- Backend: `backend/main.py` (endpoints y callback)
- Models: `backend/models.py` (tablas de BD)
- Frontend: Frontend app integración de Google Sign-In

