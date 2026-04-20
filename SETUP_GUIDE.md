# 🎓 WE SPEAK - Guía de Instalación y Configuración

## ¿Qué se ha hecho?

Se han instalado y configurado correctamente todas las librerías necesarias para el proyecto, además de se ha creado una estructura completa de módulos de aprendizaje por nivel.

### 1. **Instalación de librerías** ✅
- **Backend:** Python 3.11 con todas las dependencias (FastAPI, SQLAlchemy, Pydantic, etc.)
- **Mobile:** Python 3.11 con Kivy 2.3.1 y dependencias necesarias
- **Nuevo entorno virtual:** `backend/venv_311/` con todas las librerías

### 2. **Módulos de Aprendizaje** ✅
Se crearon **18 lecciones** distribuidas en 3 niveles:

#### **PRINCIPIANTE** (6 lecciones)
1. **Inglés Técnico y de Especialidad**
   - Vocabulario Técnico Básico
   - Frases Comunes en IT
   - Pronunciación Técnica

2. **Actividad Práctica**
   - Ejercicios de Conversación Básica
   - Listening Comprehension - Nivel 1
   - Escritura de Emails Técnicos Simples

#### **INTERMEDIO** (6 lecciones)
1. **Comunicación Profesional**
   - Reuniones Profesionales Efectivas
   - Presentaciones Técnicas
   - Negociación Básica en Inglés

2. **Inglés para TI/Soporte Técnico**
   - Vocabulario Avanzado de IT
   - Troubleshooting y Soporte Remoto
   - Lectura y Escritura de Documentación Técnica

#### **AVANZADO** (6 lecciones)
1. **Habilidades Interpersonales**
   - Liderazgo en Equipos Técnicos
   - Negociación Avanzada
   - Feedback y Desarrollo Profesional

2. **Presentaciones y Reuniones**
   - Presentaciones Públicas Avanzadas
   - Facilitación de Reuniones Ejecutivas
   - Comunicación en Crisis

### 3. **Nuevos Endpoints API** ✅
Se agregaron tres nuevos endpoints al backend:

- `GET /levels` - Obtiene todos los niveles disponibles
- `GET /lessons?level=PRINCIPIANTE` - Filtra lecciones por nivel
- `POST /lessons/{id}/complete` - Marca una lección como completada

### 4. **Interfaz Mobile Actualizada** ✅
- Botones para filtrar lecciones por nivel (Principiante, Intermedio, Avanzado)
- Visualización de módulos correctamente
- Funcionalidad para marcar lecciones como completadas

---

## 🚀 Cómo Ejecutar el Proyecto

### Opción 1: Setup Automático (RECOMENDADO)

1. En el directorio raíz del proyecto, ejecuta:
```bash
setup_environment.bat
```

Este script ejecutará automáticamente:
- Creación de entornos virtuales
- Instalación de dependencias
- Creación de la base de datos
- Creación de 18 lecciones

### Opción 2: Setup Manual

#### Backend
```bash
cd backend

# Crear/usar entorno virtual con Python 3.11
py -3.11 -m venv venv_311
venv_311\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Crear base de datos y cargar datos
python create_lessons_seed.py

# Ejecutar servidor
python main.py
# El servidor estará en http://localhost:8000
```

#### Mobile (en otra terminal)
```bash
cd mobile

# Activar entorno virtual (ya existe)
venv\Scripts\activate

# Ejecutar app
python main.py
```

---

## 📋 Archivos Modificados

### Backend
- **`backend/models.py`** - Agregado `LearningLevel` enum y campo `level` en tabla Lesson
- **`backend/main.py`** - Agregados 3 nuevos endpoints
- **`backend/create_lessons_seed.py`** - Script NUEVO que crea 18 lecciones

### Mobile
- **`mobile/screens/lessons_screen.py`** - Actualizado para:
  - Mostrar botones de filtrado por nivel
  - Filtrar lecciones por nivel del usuario
  - Llamar correctamente al endpoint para completar lecciones

### DevOps
- **`setup_environment.bat`** - Script NUEVO para automatizar setup

---

## ✅ Verificación

Para verificar que todo funciona correctamente:

1. **Backend funcionando:**
```bash
cd backend
venv_311\Scripts\python.exe -m py_compile main.py
# Debería completarse sin errores
```

2. **Mobile funcionando:**
```bash
cd mobile
venv\Scripts\python.exe -c "
import kivy
print(f'Kivy {kivy.__version__} OK')
"
```

3. **Base de datos:**
```bash
# Debería existir app.db en la raíz del proyecto
ls app.db
```

4. **Lecciones cargadas:**
```bash
cd backend
venv_311\Scripts\python.exe -c "
from models import Lesson
from database import SessionLocal
db = SessionLocal()
count = db.query(Lesson).count()
print(f'Total lecciones: {count}')  # Debe ser 18
"
```

---

## 🔧 Estructura de Directorios

```
mobile-chatbot-app/
├── backend/
│   ├── venv_311/              # Nuevo entorno virtual
│   ├── main.py                # API FastAPI
│   ├── models.py              # Modelos SQLAlchemy (actualizado)
│   ├── create_lessons_seed.py # Script para poblaf BD (nuevo)
│   └── requirements.txt
│
├── mobile/
│   ├── venv/                  # Entorno Kivy
│   ├── main.py
│   ├── screens/
│   │   └── lessons_screen.py  # Actualizado con filtros por nivel
│   └── requirements.txt
│
├── app.db                      # Base de datos SQLite
├── setup_environment.bat       # Script de setup (nuevo)
└── README.md
```

---

## 📝 Notas Importantes

1. **Python 3.11:** Se utiliza Python 3.11 (NO 3.14) porque Kivy tiene mejor compatibilidad
2. **Base de datos:** Se crea automáticamente en la raíz del proyecto como `app.db`
3. **Lecciones:** Las 18 lecciones se crean automáticamente al ejecutar `create_lessons_seed.py`
4. **Niveles:** Los niveles son: PRINCIPIANTE, INTERMEDIO, AVANZADO

---

## 🐛 Troubleshooting

### Problem: "No module named 'kivy'"
**Solución:** 
```bash
cd mobile
venv\Scripts\pip install kivy[base]
```

### Problem: "table lessons has no column named level"
**Solución:** 
```bash
# Eliminar la base de datos vieja
rm app.db

# Recrear ejecutando el seed
cd backend
python create_lessons_seed.py
```

### Problem: Python 3.11 no encontrado
**Solución:** Asegúrate de tener Python 3.11 instalado en tu sistema
```bash
py -3.11 --version
```

---

## ✨ Próximos Pasos Sugeridos

1. **Agregar audio:** Vincular archivos de audio a las lecciones
2. **Crear quizzes:** Agregar preguntas asociadas a cada lección
3. **Sistema de logros:** Expandir el sistema de achievements
4. **Gamificación:** Agregar más elementos interactivos
5. **Internationalization:** Soporte para múltiples idiomas

---

Para preguntas o problemas, contacta con el equipo de desarrollo.
