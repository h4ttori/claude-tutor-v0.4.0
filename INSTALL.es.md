# Instalación de claude-tutor v0.4.0

Guía paso a paso. Toda la parte automatizable la hace `install.bat`. La única acción manual restante es subir el plugin a Cowork desde su UI.

---

## Antes de empezar

Asegurate de tener instalado:

1. **Cowork** (Claude Desktop): https://claude.ai/download
2. **Python 3.10 o superior**: https://python.org/downloads/
   - Durante la instalación, **marcá "Add Python to PATH"**.
3. Una cuenta de **Google** con acceso a NotebookLM (https://notebooklm.google.com/).

Verificá Python en `cmd`:

```cmd
python --version
```

Tiene que devolver algo tipo `Python 3.10.x` o superior. Si dice "Python no se reconoce", reinstalá Python con "Add to PATH" marcado, o agregalo manualmente.

---

## Paso 1 — Ejecutar el instalador automático

Doble clic en **`install.bat`** (o desde `cmd`: `install.bat`).

El instalador hace estos 6 pasos automáticamente:

1. Verifica que Python esté en PATH.
2. Verifica que Cowork esté instalado en `%APPDATA%\Claude`.
3. Instala las dependencias Python: `notebooklm-py[browser]` y `mcp`.
4. Copia el plugin a `%USERPROFILE%\.claude-tutor\plugin\`.
5. Lanza `notebooklm login` para autenticarte con Google (te abre el browser).
6. Registra el MCP server `notebooklm-bridge` en `%APPDATA%\Claude\claude_desktop_config.json`.

Al final cierra Cowork si estaba abierto.

### Si algún paso falla

- **Python error:** confirmá `python --version` y "Add to PATH".
- **pip install error:** ejecutá manualmente `pip install --user "notebooklm-py[browser]" mcp`.
- **NotebookLM login error:** ejecutá `notebooklm login` directamente; al final probá con `notebooklm auth check`.
- **Permisos:** corré el `.bat` como administrador (clic derecho → "Ejecutar como administrador").

---

## Paso 2 — Cargar el plugin en Cowork (manual, una sola vez)

Cowork no tiene auto-discover de plugins locales: hay que cargarlo desde su UI la primera vez.

1. Abrí **Cowork**.
2. Andá a **Settings → Plugins** (o **Configuración → Plugins**).
3. Hacé clic en **"Add local plugin"** (o "Subir plugin local").
4. Seleccioná la carpeta: **`%USERPROFILE%\.claude-tutor\plugin`**
   - Tip: pegá esa ruta directo en la barra del file picker.
5. Activá el plugin si no se activa solo.

A partir de acá, en cualquier chat de Cowork las skills del plugin están disponibles.

---

## Paso 3 — Probarlo

En un chat nuevo de Cowork, decí:

> "lista mis notebooks de NotebookLM"

Si todo anduvo bien, vas a ver una lista de tus notebooks reales.

Después decí:

> "configurar tutor"

Y arranca el flujo de configuración de tu primera ruta de aprendizaje.

---

## Estructura post-instalación

```
%USERPROFILE%\.claude-tutor\
└── plugin\
    ├── .claude-plugin\plugin.json
    ├── .mcp.json
    ├── README.md
    ├── agents\tutor.md
    ├── servers\
    │   ├── notebooklm_server.py
    │   └── requirements.txt
    └── skills\
        ├── learn\
        ├── my-progress\
        ├── notebooklm-bridge\
        ├── quiz\
        └── tutor-setup\

%APPDATA%\Claude\claude_desktop_config.json   ← incluye notebooklm-bridge
```

Tus **rutas de aprendizaje** (sesiones, progreso, badges) viven en el **workspace** que vos elijas dentro de Cowork — no en la carpeta del plugin. Eso permite versionarlas / sincronizarlas / compartirlas independientemente.

---

## Troubleshooting

### El MCP server no responde / no veo las tools `mcp__notebooklm-bridge__*`

1. Cerrá Cowork del todo (verificá en el system tray).
2. Verificá que `%APPDATA%\Claude\claude_desktop_config.json` contiene la entrada `"notebooklm-bridge"` apuntando al `notebooklm_server.py`.
3. Verificá que `notebooklm auth check` retorna OK desde `cmd`.
4. Reabrí Cowork.

### La skill `learn` dice "no hay aprendices registrados"

Es esperable la primera vez. Decí "configurar tutor" y se crea tu primer perfil.

### Quiero re-instalar / actualizar

Corré `uninstall.bat` y después `install.bat` de nuevo. Tus rutas de aprendizaje (en el workspace) no se tocan.

---

## Desinstalar

Doble clic en **`uninstall.bat`**.

- Borra: `%USERPROFILE%\.claude-tutor\` y la entrada de `claude_desktop_config.json`.
- Mantiene: tus rutas de aprendizaje, dependencias Python, autenticación NotebookLM.
- Después en Cowork: *Settings → Plugins* y desactivá / remové claude-tutor.
