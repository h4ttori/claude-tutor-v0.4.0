@echo off
setlocal enabledelayedexpansion

REM ============================================================
REM  claude-tutor — Desinstalador
REM  No borra: tus rutas de aprendizaje en el workspace,
REM            la cuenta de NotebookLM (queda autenticada),
REM            las dependencias Python (notebooklm-py, mcp)
REM  Si borra: archivos del plugin instalado y entrada en
REM            claude_desktop_config.json
REM ============================================================

set "PLUGIN_DEST=%USERPROFILE%\.claude-tutor"
set "CLAUDE_CONFIG=%APPDATA%\Claude\claude_desktop_config.json"

echo.
echo ============================================================
echo   claude-tutor — Desinstalador
echo ============================================================
echo.
echo  Esto va a:
echo   - Borrar:  %PLUGIN_DEST%
echo   - Quitar:  notebooklm-bridge de claude_desktop_config.json
echo   - Cerrar:  Cowork (para que tome los cambios)
echo.
echo  NO se va a borrar:
echo   - Tus rutas de aprendizaje (estan en tu workspace)
echo   - Las dependencias Python (notebooklm-py, mcp)
echo   - La autenticacion con NotebookLM
echo.
choice /M "Continuar"
if errorlevel 2 exit /b 0

echo.
echo Cerrando Cowork...
taskkill /F /IM Claude.exe >nul 2>&1

echo Borrando plugin...
if exist "%PLUGIN_DEST%" rmdir /S /Q "%PLUGIN_DEST%"

echo Quitando entrada de claude_desktop_config.json...
python -c "import json,sys,pathlib; p=pathlib.Path(r'%CLAUDE_CONFIG%'); d=json.loads(p.read_text(encoding='utf-8')) if p.exists() else {}; d.get('mcpServers',{}).pop('notebooklm-bridge',None); p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8') if p.exists() else None"

echo.
echo Listo. claude-tutor desinstalado. Reabri Cowork si queres seguir usandolo.
pause
