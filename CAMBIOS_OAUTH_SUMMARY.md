# Resumen de Cambios - OAuth 2.0 Configuration

## 📝 Archivos Modificados

### 1. `backend/models.py`
**Cambio**: Agregadas 2 nuevas tablas

```python
# NUEVA TABLA 1: Profesores Autorizados
class AuthorizedTeacher(Base):
    """Lista blanca de profesores autorizados a registrarse como 'profesor'"""
    __tablename__ = "authorized_teachers"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    full_name = Column(String, nullable=True)
    institution = Column(String, nullable=True)
    authorized_at = Column(DateTime, default=datetime.utcnow)
    authorized_by_admin = Column(Integer, ForeignKey("users.id"), nullable=True)

# NUEVA TABLA 2: Registro de Cambios de Rol (Auditoría)
class RoleChangeLog(Base):
    """Registro de auditoría de cambios de rol"""
    __tablename__ = "role_change_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    old_role = Column(String)
    new_role = Column(String)
    changed_by_admin = Column(Integer, ForeignKey("users.id"))
    changed_at = Column(DateTime, default=datetime.utcnow)
    reason = Column(String, nullable=True)
```

---

### 2. `backend/main.py`
**Cambios**: +3 nuevos Pydantic models, +6 nuevos endpoints, mejorado callback OAuth

#### 2.1 Imports Actualizados
```python
# ANTES:
from models import User, Lesson, LessonProgress, Quiz, QuizQuestion, QuizAttempt, Achievement, UserAchievement

# DESPUÉS:
from models import User, Lesson, LessonProgress, Quiz, QuizQuestion, QuizAttempt, Achievement, UserAchievement, AuthorizedTeacher, RoleChangeLog
```

#### 2.2 Nuevos Pydantic Models
```python
class AuthorizeTeacherRequest(BaseModel):
    email: str
    full_name: str = ""
    institution: str = ""

class ChangeUserRoleRequest(BaseModel):
    user_id: int
    new_role: str  # "admin", "profesor", "estudiante"
    reason: str = ""

class GetCurrentUserResponse(BaseModel):
    id: int
    username: str
    email: str
    full_name: str
    role: str
    level: int
    xp: int
    streak_days: int
```

#### 2.3 Función migrate_db() Mejorada
```python
def migrate_db():
    from sqlalchemy import inspect, text
    inspector = inspect(engine)
    existing_cols = {col["name"] for col in inspector.get_columns("users")}
    
    with engine.begin() as conn:
        if "documento_tipo" not in existing_cols:
            conn.execute(text("ALTER TABLE users ADD COLUMN documento_tipo VARCHAR"))
        # ... resto de columns ...
    
    # NUEVO: Crear tablas de autorización
    try:
        AuthorizedTeacher.__table__.create(engine, checkfirst=True)
        RoleChangeLog.__table__.create(engine, checkfirst=True)
    except Exception as e:
        print(f"Tablas de autorización ya existen: {e}")
```

#### 2.4 Callback de Google Mejorado
**Antes**: Solo detección de admin vs estudiante
**Después**: Detección de admin vs profesor vs estudiante

```python
# LÓGICA NUEVA EN GOOGLE_CALLBACK:
if email == "alnaranjo54@soy.sena.edu.co":
    role = "admin"
else:
    # Buscar en lista de profesores autorizados
    authorized_teacher = db.query(AuthorizedTeacher).filter(
        func.lower(AuthorizedTeacher.email) == email
    ).first()
    role = "profesor" if authorized_teacher else "estudiante"
```

#### 2.5 Nuevos Endpoints
```python
# 1. GET /me - Obtener usuario autenticado
@app.get("/me", response_model=dict)
def get_current_user_info(token: str = Query(None), db: Session = Depends(get_db)):
    # Retorna info del usuario actual

# 2. POST /admin/authorize-teacher - Autorizar profesor
@app.post("/admin/authorize-teacher", response_model=dict)
def authorize_teacher(req: AuthorizeTeacherRequest, token: str = Query(None), db: Session = Depends(get_db)):
    # Solo admin puede autorizar

# 3. GET /admin/authorized-teachers - Listar profesores autorizados
@app.get("/admin/authorized-teachers", response_model=dict)
def list_authorized_teachers(token: str = Query(None), db: Session = Depends(get_db)):
    # Retorna lista completa

# 4. DELETE /admin/authorized-teachers/{teacher_id} - Remover profesor
@app.delete("/admin/authorized-teachers/{teacher_id}", response_model=dict)
def remove_authorized_teacher(teacher_id: int, token: str = Query(None), db: Session = Depends(get_db)):
    # Elimina de la lista de autorizados

# 5. POST /admin/users/{user_id}/role - Cambiar rol de usuario
@app.post("/admin/users/{user_id}/role", response_model=dict)
def change_user_role(user_id: int, req: ChangeUserRoleRequest, token: str = Query(None), db: Session = Depends(get_db)):
    # Admin cambia el rol, se registra en RoleChangeLog
```

---

### 3. `backend/.env` 
**Ya configurado** ✅

```env
# Google OAuth 2.0 (Desktop / Escritorio)
GOOGLE_CLIENT_ID=992730654575-8vclf9jjg2ro23dlkl4up00ege6eeesv.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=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
GOOGLE_REDIRECT_URI=http://localhost:8000/auth/google/callback
FRONTEND_URL=http://localhost:5173
```

---

## 📁 Nuevos Archivos Creados

### 1. `OAUTH_SETUP_GUIDE.md`
Guía completa de configuración con:
- Variables de entorno
- Flujo de OAuth 2.0
- Documentación de endpoints
- Explicación de roles
- Ejemplos de uso
- Troubleshooting

### 2. `OAUTH_CLIENT_EXAMPLES.md`
Ejemplos prácticos para:
- Frontend React/Vite
- Admin panel (gestión de profesores)
- Cliente Desktop Python/Kivy
- API helpers
- Tests

### 3. `QUICK_START_OAUTH.md`
Guía rápida de inicio con:
- Resumen de cambios
- Cómo iniciar
- Tests prácticos
- Comandos útiles
- Troubleshooting rápido

### 4. `CAMBIOS_OAUTH_SUMMARY.md` (este archivo)
Resumen técnico de qué cambió dónde

---

## 🔄 Flujos Finales

### Flujo 1: Admin Login
```
1. Admin abre app → /login
2. Clicks "Login con Google"
3. GET /auth/google/login → recibe URL + state
4. Redirige a Google
5. Autentica con: alnaranjo54@soy.sena.edu.co
6. Google redirige a /auth/google/callback?code=...&state=...
7. Backend:
   - Intercambia code por token de Google
   - Obtiene email del usuario
   - Detecta que es hardcoded admin email
   - Asigna role = "admin"
   - Crea usuario si no existe
   - Genera JWT
8. Redirige a: http://localhost:5173/?token=JWT&user=USER_JSON
9. Frontend guarda token + user en localStorage
10. Frontend ve role="admin" → redirige a /admin-dashboard
11. Admin abre panel de gestión
```

### Flujo 2: Profesor Autorizado
```
1. Admin en /admin-dashboard
2. Clicks "Autorizar Profesor"
3. POST /admin/authorize-teacher con email: maria@escuela.com
4. Backend crea registro en AuthorizedTeacher
5. Más tarde, María abre app → /login
6. Clicks "Login con Google"
7. Se autentica con maria@escuela.com
8. Backend:
   - Obtiene email maria@escuela.com
   - Busca en AuthorizedTeacher → ENCONTRADO
   - Asigna role = "profesor"
   - Crea usuario
   - Genera JWT
9. María ve role="profesor" → /teacher-dashboard
```

### Flujo 3: Estudiante Regular
```
1. Juan abre app → /login
2. Clicks "Login con Google"
3. Se autentica con juan.perez@gmail.com
4. Backend:
   - Email no es admin
   - Email NO está en AuthorizedTeacher
   - Asigna role = "estudiante"
   - Crea usuario
   - Genera JWT
5. Juan ve role="estudiante" → /student-dashboard
```

---

## 🔐 Validaciones de Seguridad

| Validación | Location | Propósito |
|-----------|----------|----------|
| CSRF State Token | `/auth/google/login` | Prevenir CSRF en OAuth |
| JWT Signature | Todos los endpoints | Validar autenticidad del token |
| Role Check | `/admin/*` endpoints | Solo admin puede cambiar roles |
| Email Uniqueness | `authorized_teachers` | Evitar duplicados |
| Email Lowercasing | Callback de Google | Normalizar búsquedas |

---

## 📊 Cambios en BD

### Tablas Nuevas
- `authorized_teachers` (4 columnas)
- `role_change_logs` (6 columnas)

### Columnas Existentes (sin cambios)
- Users: `google_id`, `oauth_provider` ya existían

### Migrations Automáticas
- Se ejecutan al startup en `on_startup()`
- Si tablas ya existen, no fallan
- Compatible con BD existente

---

## ✅ Testing Checklist

- [ ] Backend inicia sin errores
- [ ] GET /auth/google/login devuelve URL válida
- [ ] Admin login con Google funciona
- [ ] Admin puede autorizar profesor
- [ ] Profesor login y obtiene rol "profesor"
- [ ] Estudiante login regular y obtiene rol "estudiante"
- [ ] Admin puede cambiar rol de usuario
- [ ] GET /admin/authorized-teachers lista profesores
- [ ] DELETE elimina profesor de lista
- [ ] JWT tokens persisten entre requests

---

## 🎯 Objetivo Actual Logrado

✅ OAuth 2.0 configurado con 3 roles:
- Admin (hardcoded)
- Profesor (autorizado por admin)
- Estudiante (default)

✅ BD con nuevas tablas de autorización

✅ 6 nuevos endpoints de admin

✅ Documentación completa para clientes

**Próximo paso**: Integración en frontend/mobile

