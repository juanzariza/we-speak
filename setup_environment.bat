@echo off
REM ============================================
REM  WE SPEAK - Setup Automático
REM  Configura entornos virtuales e instala dependencias
REM ============================================

echo.
echo ============================================
echo   WE SPEAK - Configuracion Automatica
echo ============================================
echo.

REM BACKEND SETUP
echo [1/4] Configurando BACKEND con Python 3.11...
cd backend

REM Crear nuevo venv si no existe
if not exist venv_311 (
    echo     Creando entorno virtual...
    py -3.11 -m venv venv_311
)

REM Instalar dependencias
echo     Instalando dependencias...
call venv_311\Scripts\pip install --upgrade pip > nul 2>&1
call venv_311\Scripts\pip install -q -r requirements.txt

echo     Backend configurado: venv_311/
cd ..

REM MOBILE SETUP
echo [2/4] Verificando MOBILE con Python 3.11...
cd mobile

REM Usar venv existente si está disponible
if not exist venv\Scripts\activate (
    echo     Creando entorno virtual mobile...
    py -3.11 -m venv venv
)

REM Instalar/verificar dependencias
echo     Verificando dependencias Kivy...
call venv\Scripts\pip install --upgrade -q kivy[base] requests > nul 2>&1

echo     Mobile configurado: venv/
cd ..

REM BASE DE DATOS
echo [3/4] Creando estructura de base de datos...
cd backend

REM Ejecutar script seed
call venv_311\Scripts\python.exe create_lessons_seed.py > nul 2>&1

if exist ..\app.db (
    echo     Base de datos creada: app.db
) else (
    echo     ERROR: No se pudo crear la base de datos
    pause
    exit /b 1
)
cd ..

REM RESUMEN
echo [4/4] Configuracion completada!
echo.
echo ============================================
echo   ENTORNOS CONFIGURADOS
echo ============================================
echo.
echo BACKEND:
echo   - Python: 3.11
echo   - Entorno: backend/venv_311/
echo   - Ejecutar: backend\venv_311\Scripts\python.exe main.py
echo.
echo MOBILE:
echo   - Python: 3.11
echo   - Entorno: mobile/venv/
echo   - Ejecutar: mobile\venv\Scripts\python.exe main.py
echo.
echo BASE DE DATOS:
echo   - Archivo: app.db (en la raiz del proyecto)
echo   - Lecciones: 18 (distribuidas en 3 niveles)
echo.
echo MODULOS DE APRENDIZAJE:
echo   PRINCIPIANTE:
echo     - Ingles Tecnico y de Especialidad
echo     - Actividad Practica
echo.
echo   INTERMEDIO:
echo     - Comunicacion Profesional
echo     - Ingles para TI/Soporte Tecnico
echo.
echo   AVANZADO:
echo     - Habilidades Interpersonales
echo     - Presentaciones y Reuniones
echo.
echo ============================================
echo.
echo PROXIMO PASO: Ejecutar el backend primero
echo   cd backend
echo   venv_311\Scripts\python.exe main.py
echo.
pause
