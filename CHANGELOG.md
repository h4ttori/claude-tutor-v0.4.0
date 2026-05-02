# Changelog

> 🇪🇸 **Versión en español:** [CHANGELOG.es.md](CHANGELOG.es.md)

All notable changes to this project are documented here. Format based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [0.4.0] — 2026-05-02

### Added
- **Multi-learner support**: several people can use the plugin on the same PC with completely independent progress (family, team, classroom).
- **Multi-session support**: each learner can have several learning paths in parallel (e.g.: React Native, Python, AWS).
- Index file `tutor-sessions-index.json` and learner registry `tutor-learners.json` in the workspace.
- Folder structure `tutor-sessions/<learner_id>/<session_id>/{session,progress}.json`.
- `tutor-setup` skill v0.4.0: first asks who the learner is, offers to create a new profile.
- `learn` skill v0.4.0: in Step 0 identifies the learner, filters paths by learner, asks which one to load if there are several.
- Automatic Windows installer (`install.bat`) that resolves Python dependencies, NotebookLM login and MCP server registration.
- Helper `scripts/register_mcp.py` that safely merges `claude_desktop_config.json` (does not overwrite other MCP servers).
- Reversible `uninstall.bat` (preserves learning paths, Python deps, and authentication).
- Full documentation: `README.md`, `INSTALL.md`, this `CHANGELOG.md` (EN + ES versions).

### Changed
- Session file schema split into two: `session.json` (static) and `progress.json` (dynamic).
- `learner_id` added to `session.json` and `progress.json` for unambiguous identification.
- `tutor-sessions-index.json` v2 with `active_session_per_learner` field (learner→active session map).

### Fixed
- MCP server `notebooklm_server.py` with multiple fixes for Windows + Python 3.13:
  - `encoding="utf-8"` and `errors="replace"` in `subprocess.run` to avoid `UnicodeDecodeError` with characters like ✓.
  - `env={"PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1"}` to avoid `UnicodeEncodeError` from the CLI via `rich`.
  - `stdin=subprocess.DEVNULL` to isolate the subprocess from the MCP server's stdio pipe.
  - `creationflags=CREATE_NO_WINDOW` on Windows to avoid console flicker.
  - Expanded candidate list in `_find_notebooklm()` to include Python 3.13 and alternative paths.

## [0.1.0] — 2026-05-01

### Added
- Initial plugin version with 5 skills: `tutor-setup`, `learn`, `quiz`, `my-progress`, `notebooklm-bridge`.
- MCP server `notebooklm-bridge` exposing NotebookLM as MCP tools via the `notebooklm-py` CLI wrapper.
- Gamification system: 6 levels (Novice → Legend), badges, XP per concept cleared, daily streak.
- Single-session support (one learner, one path).
