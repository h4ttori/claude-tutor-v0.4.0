---
name: notebooklm-bridge
description: >
  Use this skill when the user wants to interact with Google NotebookLM from Cowork:
  browse notebooks, extract content, generate quizzes, podcasts, mind maps, study guides,
  or flashcards. Trigger on: "mis notebooks", "abrir notebook", "qué tengo en NotebookLM",
  "extrae el contenido de", "genera un quiz de mi notebook", "crea un podcast de",
  "genera un mind map", "flashcards de mi notebook", "exporta el material de NotebookLM",
  "pregunta a mi notebook", "usa NotebookLM", "conecta con NotebookLM".
  Also trigger when the user wants to load NotebookLM content into the tutor (tutor-setup).
metadata:
  version: "1.0.0"
---

# Skill: notebooklm-bridge

Connect Cowork to the user's Google NotebookLM via the local MCP server.
Use the `mcp__notebooklm-bridge__*` tools to operate NotebookLM in real-time.

---

## Prerequisite check

Before any operation, verify the server is working:
1. Call `mcp__notebooklm-bridge__check_auth`
2. If it returns an error or "not authenticated": tell the user to run `notebooklm login` in their terminal and retry.
3. If it returns an email: proceed.

---

## Workflow: Explorar los notebooks del usuario

When the user wants to see what they have in NotebookLM:

1. Call `mcp__notebooklm-bridge__list_notebooks`
2. Present the list clearly:
   ```
   📚 Tus Notebooks en NotebookLM
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
   1. [Nombre] — ID: [id_corto...]  ([N] fuentes)
   2. [Nombre] — ID: [id_corto...]  ([N] fuentes)
   ```
3. Ask which notebook they want to work with.
4. Call `mcp__notebooklm-bridge__list_sources` for that notebook.
5. Show the sources list with titles and types.

---

## Workflow: Cargar material al Tutor

When the user wants to use a NotebookLM notebook as the learning source for Claude Tutor:

1. List notebooks → user selects one.
2. List sources → show what's available.
3. Ask which sources to include (all or specific ones).
4. Call `mcp__notebooklm-bridge__export_notebook_content` with the selected notebook.
5. Also call `mcp__notebooklm-bridge__get_notebook_summary` to get the AI-generated overview.
6. Combine summary + exported content.
7. Automatically trigger the `tutor-setup` skill with this content as the material source.
   - Pre-fill the topic from the notebook name/summary.
   - No need to ask the user to paste anything — the content is already here.

---

## Workflow: Preguntar al notebook

When the user has a specific question and wants NotebookLM's grounded answer:

1. Identify which notebook (ask if not clear).
2. Call `mcp__notebooklm-bridge__ask_notebook` with the question.
3. Present the answer with its source citations.
4. Offer: "¿Quieres que profundice esto en una sesión de tutor?"

---

## Workflow: Generar artefactos

For each artifact type, follow this pattern:

### Quiz
1. Call `mcp__notebooklm-bridge__generate_quiz` (with optional instructions).
2. Get the artifact/job ID from the response.
3. Poll with `mcp__notebooklm-bridge__poll_artifact` every ~10 seconds until ready.
4. Present the quiz content to the user.
5. Offer to import it into the Claude Tutor quiz flow.

### Audio Overview (Podcast)
1. Call `mcp__notebooklm-bridge__generate_audio`.
2. Poll until ready.
3. Ask if they want to download it: call `mcp__notebooklm-bridge__download_artifact` with output_path.

### Mind Map
1. Call `mcp__notebooklm-bridge__generate_mind_map`.
2. Poll until ready.
3. Present the mind map structure as text or offer to download.

### Study Guide / Flashcards
1. Call the corresponding generate tool.
2. Poll until ready.
3. Present content and offer to save as a file.

---

## Polling pattern

When waiting for artifact generation (async operations):
```
Generando [tipo]... (esto puede tomar 30-90 segundos)
```
Poll every 15 seconds. After each poll:
- If status is "pending" or "processing": wait and try again.
- If status is "ready": show the result.
- If status is "failed": report the error and suggest retry.
- Max 8 retries (2 minutes total). If still not ready, tell the user to check back.

---

## Integration with Claude Tutor

The key power of this skill is feeding NotebookLM content directly into tutor-setup:

| NotebookLM tool | Tutor use |
|----------------|-----------|
| `export_notebook_content` | Material source for `tutor-setup` |
| `get_notebook_summary` | Topic detection and learning path seed |
| `generate_quiz` | External quiz to compare with Claude Tutor quiz |
| `generate_study_guide` | Reference material for learning sessions |
| `ask_notebook` | Source of truth verification during lessons |

When a user says "quiero estudiar este notebook con el tutor":
1. Export the content via this skill.
2. Pass it to `tutor-setup` automatically.
3. The tutor builds the learning path from the actual NotebookLM sources.

---

## Error handling

| Error | Response |
|-------|----------|
| "not authenticated" | "Necesitas autenticarte: corre `notebooklm login` en tu terminal." |
| "executable not found" | "Instala el paquete: `pip install notebooklm-py` y luego `notebooklm login`." |
| "notebook not found" | "No encontré ese notebook. Usa `list_notebooks` para ver los IDs correctos." |
| Timeout | "La operación tardó demasiado. Intenta con menos fuentes o un notebook más pequeño." |

Never expose raw stack traces. Translate errors into actionable instructions.
