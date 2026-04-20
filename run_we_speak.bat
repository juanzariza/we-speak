@echo off
TITLE WE SPEAK Launcher

REM Ir al directorio raíz del proyecto
cd /d "%~dp0"

REM Encontrar el intérprete Python del backend
set "BACKEND_DIR=%~dp0backend\"
set "BACKEND_PY="
if exist "%BACKEND_DIR%venv_backend\Scripts\python.exe" set "BACKEND_PY=%BACKEND_DIR%venv_backend\Scripts\python.exe"
if not defined BACKEND_PY if exist "%BACKEND_DIR%venv_311\Scripts\python.exe" set "BACKEND_PY=%BACKEND_DIR%venv_311\Scripts\python.exe"
if not defined BACKEND_PY if exist "%BACKEND_DIR%venv\Scripts\python.exe" set "BACKEND_PY=%BACKEND_DIR%venv\Scripts\python.exe"
if not defined BACKEND_PY set "BACKEND_PY=python"

REM Encontrar el intérprete Python para la app móvil
set "MOBILE_DIR=%~dp0mobile\"
set "MOBILE_PY="
if exist "%MOBILE_DIR%venv\Scripts\pythonw.exe" set "MOBILE_PY=%MOBILE_DIR%venv\Scripts\pythonw.exe"
if not defined MOBILE_PY if exist "%MOBILE_DIR%venv_mobile\Scripts\pythonw.exe" set "MOBILE_PY=%MOBILE_DIR%venv_mobile\Scripts\pythonw.exe"
if not defined MOBILE_PY if exist "%MOBILE_DIR%venv\Scripts\python.exe" set "MOBILE_PY=%MOBILE_DIR%venv\Scripts\python.exe"
if not defined MOBILE_PY if exist "%MOBILE_DIR%venv_mobile\Scripts\python.exe" set "MOBILE_PY=%MOBILE_DIR%venv_mobile\Scripts\python.exe"
if not defined MOBILE_PY set "MOBILE_PY=python"

echo [1/2] Iniciando backend de WE SPEAK...
start "WE SPEAK Backend" /min cmd /c "cd /d "%BACKEND_DIR%" && "%BACKEND_PY%" -m uvicorn main:app --host 127.0.0.1 --port 8000"

echo [2/2] Iniciando app móvil...
cd /d "%MOBILE_DIR%"
start "WE SPEAK App" "%MOBILE_PY%" main.py

echo.
echo Backend: http://127.0.0.1:8000
echo La app móvil está iniciada.
echo Cierra esta ventana si ya no la necesitas.
exit
