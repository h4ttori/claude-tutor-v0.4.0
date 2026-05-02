#!/usr/bin/env python3
"""
NotebookLM MCP Server for Claude Cowork
========================================
Wraps the notebooklm CLI to expose Google NotebookLM as MCP tools.

Requirements:
  pip install "notebooklm-py[browser]" mcp
  notebooklm login   # Authenticate once via browser

Usage (managed by Cowork via .mcp.json, no need to run manually):
  python notebooklm_server.py
"""

import subprocess
import json
import sys
import os
import shutil
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("notebooklm-bridge")

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _find_notebooklm() -> str:
    """Find the notebooklm executable, searching common locations."""
    # 1. On PATH
    found = shutil.which("notebooklm")
    if found:
        return found
    # 2. Common pip user-install locations
    candidates = [
        os.path.expanduser("~/.local/bin/notebooklm"),
        os.path.expanduser("~/AppData/Roaming/Python/Scripts/notebooklm.exe"),
        os.path.expanduser("~/AppData/Local/Programs/Python/Python311/Scripts/notebooklm.exe"),
        os.path.expanduser("~/AppData/Local/Programs/Python/Python312/Scripts/notebooklm.exe"),
        os.path.expanduser("~/AppData/Local/Programs/Python/Python313/Scripts/notebooklm.exe"),
        r"C:\Python311\Scripts\notebooklm.exe",
        r"C:\Python312\Scripts\notebooklm.exe",
        r"C:\Python313\Scripts\notebooklm.exe",
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
    raise FileNotFoundError(
        "notebooklm executable not found. Run: pip install notebooklm-py"
    )


NLM = _find_notebooklm()


def _run(args: list[str], use_json: bool = True) -> dict | list | str:
    """
    Run a notebooklm CLI command.
    Returns parsed JSON if use_json=True and output is valid JSON,
    otherwise returns raw stdout as string.
    """
    cmd = [NLM] + args
    if use_json and "--json" not in args:
        cmd.append("--json")

    # Build kwargs. On Windows, prevent a console flash and isolate stdin from the
    # parent MCP server's stdio (otherwise the child can inherit our JSON-RPC stream).
    # Force utf-8 in the child's stdout so `rich` (used by the CLI) doesn't crash on
    # ✓ / box-drawing chars when Windows defaults to cp1252.
    child_env = os.environ.copy()
    child_env["PYTHONIOENCODING"] = "utf-8"
    child_env["PYTHONUTF8"] = "1"

    popen_kwargs = {
        "capture_output": True,
        "text": True,
        "encoding": "utf-8",   # Decode child's stdout as utf-8 on our side.
        "errors": "replace",   # Be lenient with any unexpected bytes.
        "stdin": subprocess.DEVNULL,
        "timeout": 120,
        "env": child_env,
    }
    if os.name == "nt":
        popen_kwargs["creationflags"] = subprocess.CREATE_NO_WINDOW

    try:
        result = subprocess.run(cmd, **popen_kwargs)
    except subprocess.TimeoutExpired:
        return {"error": "Command timed out after 120s"}
    except Exception as e:
        return {"error": f"Subprocess failed: {type(e).__name__}: {e}"}

    if result.returncode != 0:
        err = result.stderr.strip() or result.stdout.strip()
        if "not authenticated" in err.lower() or "login" in err.lower():
            return {
                "error": "Not authenticated. Run: notebooklm login",
                "details": err,
            }
        return {"error": err}

    output = result.stdout.strip()
    if not output:
        return {"result": "OK (no output)"}

    if use_json:
        try:
            return json.loads(output)
        except json.JSONDecodeError:
            pass  # Fall through to return raw string

    return output


def _fmt(data: dict | list | str) -> str:
    """Format output for MCP tool response."""
    if isinstance(data, (dict, list)):
        return json.dumps(data, indent=2, ensure_ascii=False)
    return str(data)


# ---------------------------------------------------------------------------
# Session / Auth tools
# ---------------------------------------------------------------------------

@mcp.tool()
def check_auth() -> str:
    """
    Check NotebookLM authentication status.
    Returns the authenticated Google account email if logged in.
    Always call this first before any other tool.
    """
    result = _run(["auth", "check"], use_json=False)
    return str(result)


@mcp.tool()
def get_status() -> str:
    """
    Get the current NotebookLM session context:
    which notebook is active, conversation state, and auth status.
    """
    result = _run(["status"], use_json=False)
    return str(result)


# ---------------------------------------------------------------------------
# Notebook tools
# ---------------------------------------------------------------------------

@mcp.tool()
def list_notebooks() -> str:
    """
    List all NotebookLM notebooks for the authenticated user.
    Returns notebook IDs, names, and creation dates.
    Use notebook IDs in all other tools.
    """
    return _fmt(_run(["list"]))


@mcp.tool()
def get_notebook_summary(notebook_id: str, include_topics: bool = False) -> str:
    """
    Get an AI-generated summary of a notebook's content.

    Args:
        notebook_id: Notebook ID (full UUID or partial prefix).
                     Get IDs from list_notebooks().
        include_topics: If True, also returns suggested topics for deeper study.
    """
    args = ["summary", "--notebook", notebook_id]
    if include_topics:
        args.append("--topics")
    return _fmt(_run(args, use_json=False))


# ---------------------------------------------------------------------------
# Sources
# ---------------------------------------------------------------------------

@mcp.tool()
def list_sources(notebook_id: str) -> str:
    """
    List all sources in a notebook (URLs, PDFs, YouTube videos, etc.).
    Returns source IDs, titles, and types. Use source IDs in other tools.

    Args:
        notebook_id: Notebook ID. Get from list_notebooks().
    """
    return _fmt(_run(["source", "list", "--notebook", notebook_id]))


@mcp.tool()
def get_source_content(notebook_id: str, source_id: str) -> str:
    """
    Get the full indexed text of a specific source.
    This is the actual content NotebookLM uses to answer questions.
    Use this to extract material for the Claude Tutor learning sessions.

    Args:
        notebook_id: Notebook ID.
        source_id: Source ID. Get from list_sources().
    """
    return _fmt(_run(["source", "fulltext", source_id, "--notebook", notebook_id]))


@mcp.tool()
def add_source_url(notebook_id: str, url: str) -> str:
    """
    Add a URL as a new source to a notebook (webpage, YouTube video, etc.).

    Args:
        notebook_id: Notebook ID.
        url: Public URL to add as source.
    """
    return _fmt(_run(["source", "add", url, "--notebook", notebook_id]))


@mcp.tool()
def export_notebook_content(notebook_id: str, max_sources: int = 5) -> str:
    """
    Export the text content of all sources in a notebook.
    Aggregates content from multiple sources into one text block.
    Ideal for feeding into Claude Tutor's tutor-setup as study material.

    Args:
        notebook_id: Notebook ID.
        max_sources: Maximum number of sources to export (default 5).
    """
    # Get all sources
    sources_raw = _run(["source", "list", "--notebook", notebook_id])
    if isinstance(sources_raw, dict) and "error" in sources_raw:
        return _fmt(sources_raw)

    sources = sources_raw if isinstance(sources_raw, list) else []
    if not sources:
        return "No sources found in this notebook."

    # Limit to max_sources
    sources = sources[:max_sources]

    # Get fulltext for each
    parts = []
    for src in sources:
        src_id = src.get("id", "")
        title = src.get("title", src_id)
        if not src_id:
            continue
        content = _run(["source", "fulltext", src_id, "--notebook", notebook_id], use_json=False)
        if isinstance(content, dict) and "error" in content:
            continue
        parts.append(f"## Fuente: {title}\n\n{content}\n")

    if not parts:
        return "Could not retrieve content from any source."

    return "\n---\n".join(parts)


# ---------------------------------------------------------------------------
# Chat / Q&A
# ---------------------------------------------------------------------------

@mcp.tool()
def ask_notebook(notebook_id: str, question: str, new_conversation: bool = False) -> str:
    """
    Ask a question to a notebook using NotebookLM's grounded AI.
    Returns the answer with source citations.

    Args:
        notebook_id: Notebook ID.
        question: The question to ask.
        new_conversation: If True, starts a fresh conversation thread.
    """
    args = ["ask", question, "--notebook", notebook_id]
    if new_conversation:
        args.append("--new")
    return _fmt(_run(args))


# ---------------------------------------------------------------------------
# Artifact generation
# ---------------------------------------------------------------------------

@mcp.tool()
def generate_quiz(notebook_id: str, instructions: str = "") -> str:
    """
    Generate a quiz from a notebook's content.
    Returns a job ID — use poll_artifact to check completion and download.

    Args:
        notebook_id: Notebook ID.
        instructions: Optional custom instructions (e.g., 'focus on chapter 3 vocabulary').
    """
    args = ["generate", "quiz", "--notebook", notebook_id]
    if instructions:
        args.append(instructions)
    return _fmt(_run(args))


@mcp.tool()
def generate_audio(notebook_id: str, instructions: str = "") -> str:
    """
    Generate an audio overview (podcast-style) from a notebook.
    Returns a job ID — use poll_artifact to check completion and download.

    Args:
        notebook_id: Notebook ID.
        instructions: Optional custom focus (e.g., 'deep dive on section 2').
    """
    args = ["generate", "audio", "--notebook", notebook_id]
    if instructions:
        args.append(instructions)
    return _fmt(_run(args))


@mcp.tool()
def generate_mind_map(notebook_id: str) -> str:
    """
    Generate a mind map of the notebook's key concepts.
    Returns a job ID — use poll_artifact to check completion and download.

    Args:
        notebook_id: Notebook ID.
    """
    return _fmt(_run(["generate", "mind-map", "--notebook", notebook_id]))


@mcp.tool()
def generate_study_guide(notebook_id: str, instructions: str = "") -> str:
    """
    Generate a study guide (briefing document) from a notebook.
    Returns a job ID — use poll_artifact to check completion and download.

    Args:
        notebook_id: Notebook ID.
        instructions: Optional custom instructions.
    """
    args = ["generate", "report", "study-guide", "--notebook", notebook_id]
    if instructions:
        args.append(instructions)
    return _fmt(_run(args))


@mcp.tool()
def generate_flashcards(notebook_id: str, instructions: str = "") -> str:
    """
    Generate flashcards from a notebook for spaced repetition study.
    Returns a job ID — use poll_artifact to check completion and download.

    Args:
        notebook_id: Notebook ID.
        instructions: Optional focus instructions.
    """
    args = ["generate", "flashcards", "--notebook", notebook_id]
    if instructions:
        args.append(instructions)
    return _fmt(_run(args))


# ---------------------------------------------------------------------------
# Artifact management
# ---------------------------------------------------------------------------

@mcp.tool()
def list_artifacts(notebook_id: str) -> str:
    """
    List all generated artifacts (quizzes, audio, mind maps, etc.) for a notebook.
    Returns artifact IDs and status (pending, ready, failed).

    Args:
        notebook_id: Notebook ID.
    """
    return _fmt(_run(["artifact", "list", "--notebook", notebook_id]))


@mcp.tool()
def poll_artifact(notebook_id: str, artifact_id: str) -> str:
    """
    Check if a generated artifact is ready and get its content/download URL.
    Call this after generate_* tools to get the result.

    Args:
        notebook_id: Notebook ID.
        artifact_id: Artifact ID from list_artifacts() or generate_* result.
    """
    return _fmt(_run(["artifact", "poll", artifact_id, "--notebook", notebook_id]))


@mcp.tool()
def download_artifact(notebook_id: str, artifact_id: str, artifact_type: str, output_path: str) -> str:
    """
    Download a completed artifact to a local file.

    Args:
        notebook_id: Notebook ID.
        artifact_id: Artifact ID.
        artifact_type: One of: audio, quiz, mind-map, flashcards, report, slide-deck.
        output_path: Local file path to save to (e.g., C:/Users/luisc/Downloads/quiz.md).
    """
    return _fmt(_run([
        "download", artifact_type,
        "--notebook", notebook_id,
        "-o", output_path,
    ], use_json=False))


# ---------------------------------------------------------------------------
# Notes
# ---------------------------------------------------------------------------

@mcp.tool()
def list_notes(notebook_id: str) -> str:
    """
    List all notes saved in a notebook.

    Args:
        notebook_id: Notebook ID.
    """
    return _fmt(_run(["note", "list", "--notebook", notebook_id]))


@mcp.tool()
def get_note(notebook_id: str, note_id: str) -> str:
    """
    Get the content of a specific note.

    Args:
        notebook_id: Notebook ID.
        note_id: Note ID from list_notes().
    """
    return _fmt(_run(["note", "get", note_id, "--notebook", notebook_id]))


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    mcp.run(transport="stdio")
