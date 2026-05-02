@echo off
setlocal enabledelayedexpansion

REM ============================================================
REM  claude-tutor v0.4.0 — Instalador para Windows
REM
REM  Hace:
REM   1. Verifica Python 3.10+ y Cowork
REM   2. Instala notebooklm-py[browser] + mcp via pip
REM   3. Copia el plugin a %USERPROFILE%\.claude-tutor\plugin
REM   4. Lanza notebooklm login (autenticacion con Google)
REM   5. Registra el MCP server en claude_desktop_config.json
REM   6. Te muestra el siguiente paso manual (cargar el plugin
REM      en Cowork desde Settings -> Plugins)
REM ============================================================

set "SCRIPT_DIR=%~dp0"
set "PLUGIN_SRC=%SCRIPT_DIR%plugin"
set "PLUGIN_DEST=%USERPROFILE%\.claude-tutor\plugin"
set "CLAUDE_CONFIG=%APPDATA%\Claude\claude_desktop_config.json"
set "REGISTER_SCRIPT=%SCRIPT_DIR%scripts\register_mcp.py"

echo.
echo ============================================================
echo   claude-tutor v0.4.0 — Instalador
echo ============================================================
echo.

REM --- 1. Verificar Python ---
echo [1/6] Verificando Python...
python --version >nul 2>&1
if errorlevel 1 (
  echo   [X] Python no esta en PATH. Instalalo desde https://python.org/downloads/
  echo       y marca "Add Python to PATH" durante la instalacion.
  pause
  exit /b 1
)
for /f "tokens=2" %%v in ('python --version 2^>^&1') do set PYVER=%%v
echo   [OK] Python !PYVER!

REM --- 2. Verificar Cowork instalado ---
echo [2/6] Verificando Cowork...
if not exist "%APPDATA%\Claude" (
  echo   [X] No detecto Cowork instalado en %%APPDATA%%\Claude
  echo       Descargalo de https://claude.ai/download e instalalo primero.
  pause
  exit /b 1
)
echo   [OK] Cowork detectado

REM --- 3. Instalar dependencias Python ---
echo [3/6] Instalando dependencias Python (notebooklm-py + mcp)...
python -m pip install --user --upgrade "notebooklm-py[browser]" mcp >nul 2>&1
if errorlevel 1 (
  echo   [X] Error instalando dependencias.
  echo   Probalo a mano: pip install --user "notebooklm-py[browser]" mcp
  pause
  exit /b 1
)
echo   [OK] Dependencias instaladas

REM --- 4. Copiar el plugin a destino estable ---
echo [4/6] Copiando plugin a %PLUGIN_DEST%...
if not exist "%PLUGIN_DEST%" mkdir "%PLUGIN_DEST%"
xcopy /E /I /Y /Q "%PLUGIN_SRC%" "%PLUGIN_DEST%" >nul
if errorlevel 1 (
  echo   [X] Error copiando plugin
  pause
  exit /b 1
)
echo   [OK] Plugin copiado

REM --- 5. Login NotebookLM ---
echo [5/6] Autenticacion con NotebookLM...
notebooklm auth check >nul 2>&1
if errorlevel 1 (
  echo   No estas autenticado todavia. Voy a abrir tu browser para login.
  echo   Inicia sesion con tu cuenta de Google que tiene NotebookLM.
  echo.
  notebooklm login
  notebooklm auth check >nul 2>&1
  if errorlevel 1 (
    echo   [!] Login no se completo. Podes correrlo despues con: notebooklm login
  ) else (
    echo   [OK] Auth confirmada
  )
) else (
  echo   [OK] Ya estabas autenticado con NotebookLM
)

REM --- 6. Registrar MCP server ---
echo [6/6] Registrando MCP server en Cowork...
python "%REGISTER_SCRIPT%" "%CLAUDE_CONFIG%" "%PLUGIN_DEST%\servers\notebooklm_server.py"
if errorlevel 1 (
  echo   [X] Error registrando el MCP server
  pause
  exit /b 1
)

REM --- Cerrar Cowork si esta abierto, asi toma los cambios al reabrir ---
taskkill /F /IM Claude.exe >nul 2>&1

echo.
echo ============================================================
echo  Instalacion completada
echo ============================================================
echo.
echo  El MCP server notebooklm-bridge ya esta registrado.
echo.
echo  PASO MANUAL FINAL (necesario solo la primera vez):
echo.
echo    1. Abri Cowork
echo    2. Ve a Settings -^> Plugins -^> Add local plugin
echo    3. Selecciona la carpeta:
echo         %PLUGIN_DEST%
echo    4. Activa el plugin
echo.
echo  Despues de eso, en cualquier chat podes decir:
echo    "configurar tutor"        (para crear tu primera ruta)
echo    "siguiente leccion"       (para continuar tu aprendizaje)
echo    "mi progreso"             (para ver tus stats)
echo.
echo ============================================================
pause
