# claude-tutor

> 🇪🇸 **Versión en español:** [README.es.md](README.es.md)

Turn Claude into a personal gamified tutor that teaches from **your own NotebookLM material**. Modular learning paths, quizzes, XP, badges, and multi-learner support on the same machine.

**Version 0.4.0** · Plugin for [Claude Cowork](https://claude.ai/download).

---

## What it does

- **Learn from YOUR material:** connects to NotebookLM and uses your notebooks as the source. The tutor pulls the content and builds a learning path tailored to you.
- **Interactive sessions, not monologues:** the tutor teaches through dialogue — explains a concept, asks you to apply it, evaluates, and only advances when you've shown understanding.
- **Anchor project:** every path connects to a real project of yours. Lessons land in something concrete you're building.
- **Gamification:** XP per concept cleared, levels (Novice → Legend), badges for milestones, daily streak, quizzes with a 70% threshold to unlock the next module.
- **Multi-learner × multi-session:** you can have several paths (RN, Python, AWS), and other people (your kid, your team) can use the same machine with completely isolated progress.

## Skills included

| Skill | Typical trigger |
|-------|----------------|
| `tutor-setup` | "configure tutor", "I want to learn about X", "load this material" |
| `learn` | "let's start", "next lesson", "explain X", "continue" |
| `quiz` | "quiz", "test", "evaluate me", "test me" |
| `my-progress` | "my progress", "how much XP", "my badges" |
| `notebooklm-bridge` | "list my notebooks", "open notebook X", "ask my notebook" |

## Requirements

- **Cowork** (Claude Desktop) installed: https://claude.ai/download
- **Python 3.10+** in PATH: https://python.org/downloads/
- **A Google account with access to NotebookLM**

## Installation

See [INSTALL.md](INSTALL.md) for the detailed steps, or simply:

1. Download the latest release `.zip` from the Releases page.
2. Unzip wherever you want.
3. Double-click `install.bat` (Windows).
4. Follow the prompts — the installer handles dependencies, login and configuration.
5. Final manual step: in Cowork, *Settings → Plugins → Add local plugin* and select `%USERPROFILE%\.claude-tutor\plugin`.

To uninstall: `uninstall.bat`.

## What it feels like to use

```
User:   configure tutor
Tutor:  To personalize, what's your name?
User:   Andrea
Tutor:  Welcome Andrea. What topic do you want to learn?
        (Paste text, upload a file, or load a NotebookLM notebook)
User:   [loads "Python Course" notebook]
Tutor:  I have material on Python. Tell me your current level,
        your goal, and a project where you want to apply it...
        [...builds a 5-module path, first module unlocked...]

User:   let's start
Tutor:  M1 · Concept 1 — What is a function?
        Before I explain: what do you already know about this, even just intuition?
User:   Something that runs code when you call it
Tutor:  Good, you got the core idea. Let me complete the *why does it matter* part...
        [...the cycle continues: explain → example → task → feedback...]
```

## Project structure

Once installed and used, in your Cowork workspace (the folder you select) the following gets created:

```
<workspace>/
├── tutor-learners.json                  ← learner profiles
├── tutor-sessions-index.json            ← index of all paths
└── tutor-sessions/
    ├── andrea/
    │   ├── python/
    │   │   ├── session.json
    │   │   └── progress.json
    │   └── ...
    └── luis/
        └── react-native/
            ├── session.json
            └── progress.json
```

Your paths are plain JSON files — version them in Git, sync them across PCs, open them with any editor.

## Repository layout

```
claude-tutor/
├── README.md / README.es.md             ← this file (EN/ES)
├── INSTALL.md / INSTALL.es.md           ← installation guide (EN/ES)
├── CHANGELOG.md / CHANGELOG.es.md       ← release notes (EN/ES)
├── LICENSE                              ← MIT
├── install.bat                          ← Windows installer
├── uninstall.bat                        ← Windows uninstaller
├── scripts/
│   └── register_mcp.py                  ← config-merging helper
└── plugin/                              ← the actual plugin
    ├── .claude-plugin/plugin.json
    ├── .mcp.json
    ├── agents/tutor.md
    ├── servers/notebooklm_server.py
    └── skills/{learn,my-progress,notebooklm-bridge,quiz,tutor-setup}/
```

## License

MIT — see [LICENSE](LICENSE). Free to use, modify and distribute among family, friends, study group or team.

## Contributing / feedback

Issues, suggestions and PRs welcome. Open an issue describing the use case or bug.
