# Changelog

Todos los cambios notables a este proyecto se documentan acá. Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).

## [0.4.0] — 2026-05-02

### Agregado
- **Soporte multi-aprendiz**: varias personas pueden usar el plugin en la misma PC con progresos totalmente independientes (familia, equipo, aula).
- **Soporte multi-sesión**: cada aprendiz puede tener varias rutas de aprendizaje en paralelo (ej: React Native, Python, AWS).
- Archivo índice `tutor-sessions-index.json` y registro de aprendices `tutor-learners.json` en el workspace.
- Estructura de carpetas `tutor-sessions/<learner_id>/<session_id>/{session,progress}.json`.
- Skill `tutor-setup` v0.4.0: pregunta primero quién es el aprendiz, ofrece crear nuevo perfil.
- Skill `learn` v0.4.0: en Step 0 identifica aprendiz, filtra rutas por aprendiz, pide elegir cuál cargar si hay varias.
- Instalador automático para Windows (`install.bat`) que resuelve dependencias Python, login NotebookLM y registro del MCP server.
- Helper `scripts/register_mcp.py` que mergea con seguridad `claude_desktop_config.json` (no pisa otros MCP servers).
- Desinstalador `uninstall.bat` reversible (preserva rutas de aprendizaje, deps Python y autenticación).
- Documentación completa: `README.md`, `INSTALL.md`, este `CHANGELOG.md`.

### Cambiado
- Schema de archivos de sesión separado en dos: `session.json` (estático) y `progress.json` (dinámico).
- `learner_id` agregado a `session.json` y `progress.json` para identificación inequívoca.
- `tutor-sessions-index.json` v2 con campo `active_session_per_learner` (mapa learner→session activa).

### Arreglado
- Server MCP `notebooklm_server.py` con múltiples fixes para Windows + Python 3.13:
  - `encoding="utf-8"` y `errors="replace"` en `subprocess.run` para evitar `UnicodeDecodeError` con caracteres como ✓.
  - `env={"PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1"}` para evitar `UnicodeEncodeError` del CLI vía `rich`.
  - `stdin=subprocess.DEVNULL` para aislar el subprocess del pipe stdio del MCP server.
  - `creationflags=CREATE_NO_WINDOW` en Windows para evitar parpadeo de consola.
  - Lista de candidatos ampliada en `_find_notebooklm()` para incluir Python 3.13 y rutas alternativas.

## [0.1.0] — 2026-05-01

### Agregado
- Versión inicial del plugin con 5 skills: `tutor-setup`, `learn`, `quiz`, `my-progress`, `notebooklm-bridge`.
- Server MCP `notebooklm-bridge` que expone NotebookLM como herramientas MCP via wrapper del CLI `notebooklm-py`.
- Sistema de gamificación: 6 niveles (Novato → Leyenda), badges, XP por concepto cerrado, racha de días.
- Soporte de sesión única (un aprendiz, una ruta).
