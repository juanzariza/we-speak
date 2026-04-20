# Guía Rápida de Inicio - OAuth 2.0

## ✅ Cambios Realizados

### 1. Backend (`backend/main.py`)
- ✅ Importados nuevos modelos: `AuthorizedTeacher`, `RoleChangeLog`
- ✅ Mejorado callback de Google para detectar 3 roles:
  - **Admin** (email hardcodeado)
  - **Profesor** (email en lista de autorizados)
  - **Estudiante** (por defecto)
- ✅ Migración automática de BD al startup
- ✅ 5 nuevos endpoints de admin:
  - `GET /me` - Obtener usuario actual
  - `POST /admin/authorize-teacher` - Autorizar profesor
  - `GET /admin/authorized-teachers` - Listar profesores
  - `DELETE /admin/authorized-teachers/{id}` - Eliminar profesor
  - `POST /admin/users/{id}/role` - Cambiar rol usuario

### 2. Modelos BD (`backend/models.py`)
- ✅ Nueva tabla: `AuthorizedTeacher` (lista blanca de profesores)
- ✅ Nueva tabla: `RoleChangeLog` (auditoría de cambios de rol)
- ✅ Columnas en User ya existen: `google_id`, `oauth_provider`

### 3. Variables de Entorno (`backend/.env`)
- ✅ Credenciales Google configuradas:
  ```env
  GOOGLE_CLIENT_ID=992730654575-8vclf9jjg2ro23dlkl4up00ege6eeesv.apps.googleusercontent.com
  GOOGLE_CLIENT_SECRET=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
  GOOGLE_REDIRECT_URI=http://localhost:8000/auth/google/callback
  FRONTEND_URL=http://localhost:5173
  ```

### 4. Documentación
- ✅ `OAUTH_SETUP_GUIDE.md` - Guía completa de configuración
- ✅ `OAUTH_CLIENT_EXAMPLES.md` - Ejemplos de implementación (React, Python, etc)

---

## 🚀 Cómo Iniciar

### Paso 1: Instalar Dependencias

```bash
cd backend
pip install -r requirements.txt
```

### Paso 2: Ejecutar Backend

```bash
cd backend
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Deberías ver:
```
INFO:     Started server process [XXXXX]
INFO:     Waiting for application startup.
INFO:     Application startup complete [0.00s]
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Paso 3: Probar Endpoints

**En otra terminal:**

```bash
# Obtener URL de login de Google
curl http://localhost:8000/auth/google/login

# Respuesta esperada:
# {"authorization_url":"https://accounts.google.com/o/oauth2/v2/auth?..."}
```

---

## 📋 Flujo de Testing

### Test 1: Admin Login
1. Abre `http://localhost:8000/auth/google/login` en navegador
2. Haz clic en el URL devuelto
3. Autentica con: `alnaranjo54@soy.sena.edu.co` / `Colombia123`
4. Google redirige a: `http://localhost:5173?token=JWT_TOKEN&user=USER_JSON`
5. Verifica que `user.role === "admin"`

### Test 2: Profesor Autorizado
**Como admin (con token):**

```bash
curl -X POST http://localhost:8000/admin/authorize-teacher?token=YOUR_JWT_TOKEN \
  -H "Content-Type: application/json" \
  -d '{
    "email": "profesor@escuela.com",
    "full_name": "María García",
    "institution": "Escuela Primaria #5"
  }'
```

**Respuesta esperada:**
```json
{
  "message": "Profesor autorizado exitosamente",
  "email": "profesor@escuela.com",
  "authorized_at": "2024-04-09T12:30:45.123456"
}
```

Luego, nuevo profesor se autentica con Google:
- Verifica que `user.role === "profesor"`

### Test 3: Cambiar Rol de Usuario
**Como admin (con token):**

```bash
curl -X POST http://localhost:8000/admin/users/5/role?token=YOUR_JWT_TOKEN \
  -H "Content-Type: application/json" \
  -d '{
    "new_role": "profesor",
    "reason": "Fue contratado como docente"
  }'
```

**Respuesta esperada:**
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

## 🔑 Roles Explicados

| Rol | Quién | Cómo Obtiene | Permisos |
|-----|----|-----------|----|
| **admin** | Ana Lucia Naranjo | Email hardcodeado | - Autorizar profesores<br> - Cambiar roles<br> - Ver analíticas<br> - Gestionar BD |
| **profesor** | Docentes autorizados | Email en AuthorizedTeacher O cambio de rol | - Crear lecciones<br> - Ver progreso estudiantes<br> - Crear quizzes<br> - Calificar |
| **estudiante** | Todos los demás | OAuth por defecto | - Ver lecciones<br> - Hacer quizzes<br> - Chat con bot<br> - Ver logros |

---

## 🛡️ Seguridad

✅ **CSRF Protection**: Token `state` aleatorio cada login
✅ **JWT Tokens**: Firmados con SECRET_KEY, expiran en 30 min
✅ **RBCA**: Solo admin puede autorizar/cambiar roles
✅ **Password Hashing**: bcrypt con salt
✅ **OAuth-only Users**: Usuarios Google no tienen contraseña

---

## 📱 Integración en Clientes

### React/Vite (Web Frontend)
Ver `OAUTH_CLIENT_EXAMPLES.md` → Sección 1

### Kivy (Desktop/Mobile)
Ver `OAUTH_CLIENT_EXAMPLES.md` → Sección 3

### Cualquier Cliente HTTP
1. Llamar `GET /auth/google/login`
2. Redirigir a URL devuelta
3. Capturar callback en `GOOGLE_REDIRECT_URI`
4. Guardar token y usuario en localStorage/storage

---

## 🐛 Troubleshooting

### Error: "Google OAuth no configurado"
```
→ Verifica GOOGLE_CLIENT_ID en .env
```

### Error: "Token inválido"
```
→ Token expirado (30 min). Vuelve a hacer login
```

### Error: "Solo administradores..."
```
→ Tu usuario no es admin. Cambiar rol en BD:
   sqlite3 app.db "UPDATE users SET role='admin' WHERE id=1;"
```

### Profesor no aparece como profesor
```
→ Admin olvidó autorizar el email
   curl -X POST http://localhost:8000/admin/authorize-teacher ...
```

---

## 📞 Comandos Útiles

```bash
# Ver usuarios en BD
sqlite3 backend/app.db "SELECT id, username, email, role FROM users;"

# Ver profesores autorizados
sqlite3 backend/app.db "SELECT * FROM authorized_teachers;"

# Ver historial de cambios de rol
sqlite3 backend/app.db "SELECT * FROM role_change_logs;"

# Limpiar BD (resetear)
rm backend/app.db
# La BD se regenera automáticamente al startup

# Reiniciar backend
# (Ctrl+C y relanzar python -m uvicorn main:app --reload)
```

---

## 📖 Documentación Completa

- **Setup Detallado**: [OAUTH_SETUP_GUIDE.md](OAUTH_SETUP_GUIDE.md)
- **Ejemplos de Código**: [OAUTH_CLIENT_EXAMPLES.md](OAUTH_CLIENT_EXAMPLES.md)
- **API Docs**: http://localhost:8000/docs (después de iniciar)

---

## ✨ Próximos Pasos

1. **Frontend Web**
   - [ ] Crear componente LoginScreen con Google Sign-In
   - [ ] Crear panel de admin para autorizar profesores
   - [ ] Proteger rutas según rol

2. **Mobile/Desktop**
   - [ ] Integrar Google Sign-In SDK
   - [ ] Guardar token en storage persistente
   - [ ] Manejo de logout

3. **Producción**
   - [ ] Cambiar GOOGLE_CLIENT_ID/SECRET a credenciales prod
   - [ ] HTTPS en GOOGLE_REDIRECT_URI
   - [ ] Implementar refresh tokens
   - [ ] Validar secrets en variables de entorno seguras

---

## 📧 Contacto

Cualquier duda sobre OAuth: revisar `OAUTH_SETUP_GUIDE.md` sección 9 (Solución de Problemas)

