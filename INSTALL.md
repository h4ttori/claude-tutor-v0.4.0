# Installing claude-tutor v0.4.0

> 🇪🇸 **Versión en español:** [INSTALL.es.md](INSTALL.es.md)

Step-by-step guide. Anything that can be automated is handled by `install.bat`. The only remaining manual step is loading the plugin into Cowork from its UI.

---

## Before you start

Make sure you have:

1. **Cowork** (Claude Desktop): https://claude.ai/download
2. **Python 3.10 or higher**: https://python.org/downloads/
   - During install, **check "Add Python to PATH"**.
3. A **Google account** with access to NotebookLM (https://notebooklm.google.com/).

Verify Python in `cmd`:

```cmd
python --version
```

It should print something like `Python 3.10.x` or higher. If it says "Python is not recognized", reinstall Python with "Add to PATH" checked, or add it to PATH manually.

---

## Step 1 — Run the automatic installer

Double-click **`install.bat`** (or from `cmd`: `install.bat`).

The installer does these 6 steps automatically:

1. Verifies that Python is on PATH.
2. Verifies that Cowork is installed at `%APPDATA%\Claude`.
3. Installs the Python dependencies: `notebooklm-py[browser]` and `mcp`.
4. Copies the plugin to `%USERPROFILE%\.claude-tutor\plugin\`.
5. Runs `notebooklm login` to authenticate you with Google (opens your browser).
6. Registers the `notebooklm-bridge` MCP server in `%APPDATA%\Claude\claude_desktop_config.json`.

At the end, it closes Cowork if it was open.

### If something fails

- **Python error:** confirm `python --version` and "Add to PATH".
- **pip install error:** run manually `pip install --user "notebooklm-py[browser]" mcp`.
- **NotebookLM login error:** run `notebooklm login` directly; afterwards check with `notebooklm auth check`.
- **Permissions:** run the `.bat` as administrator (right-click → "Run as administrator").

---

## Step 2 — Load the plugin in Cowork (manual, one time only)

Cowork doesn't auto-discover local plugins by filesystem: you have to load it from its UI the first time.

1. Open **Cowork**.
2. Go to **Settings → Plugins**.
3. Click **"Add local plugin"**.
4. Select the folder: **`%USERPROFILE%\.claude-tutor\plugin`**
   - Tip: paste that path directly into the file picker's address bar.
5. Activate the plugin if it doesn't auto-activate.

From this point on, the plugin's skills are available in any Cowork chat.

---

## Step 3 — Try it out

In a new Cowork chat, say:

> "list my NotebookLM notebooks"

If everything went well, you'll see your real notebooks listed.

Then say:

> "configure tutor"

And the configuration flow for your first learning path begins.

---

## Post-install structure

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

%APPDATA%\Claude\claude_desktop_config.json   ← includes notebooklm-bridge
```

Your **learning paths** (sessions, progress, badges) live in the **workspace** you choose inside Cowork — not in the plugin folder. This lets you version / sync / share them independently.

---

## Troubleshooting

### The MCP server doesn't respond / I don't see `mcp__notebooklm-bridge__*` tools

1. Quit Cowork completely (check the system tray).
2. Verify that `%APPDATA%\Claude\claude_desktop_config.json` contains the `"notebooklm-bridge"` entry pointing to `notebooklm_server.py`.
3. Verify that `notebooklm auth check` returns OK from `cmd`.
4. Reopen Cowork.

### The `learn` skill says "no learners registered"

Expected the first time. Say "configure tutor" and your first profile gets created.

### I want to reinstall / update

Run `uninstall.bat` and then `install.bat` again. Your learning paths (in the workspace) are not touched.

---

## Uninstall

Double-click **`uninstall.bat`**.

- Removes: `%USERPROFILE%\.claude-tutor\` and the entry in `claude_desktop_config.json`.
- Keeps: your learning paths, Python deps, NotebookLM auth.
- After that in Cowork: *Settings → Plugins* and deactivate / remove claude-tutor.
