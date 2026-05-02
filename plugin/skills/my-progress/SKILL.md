---
name: my-progress
description: >
  Use this skill when the user wants to see their learning progress, XP, level, badges,
  skill inventory, or overall status. Trigger on: "mi progreso", "mis puntos", "mis logros",
  "mi nivel", "badges", "cuánto XP tengo", "cómo voy", "ver mi avance", "progreso",
  "estadísticas", "my progress", "how am I doing", "show my stats", "achievements",
  "habilidades", "habilidades dominadas", "qué sé", "inventario", "skill inventory",
  "módulos desbloqueados", "qué módulos puedo ver".
metadata:
  version: "0.2.0"
---

# Skill: my-progress

Display the full learning progress dashboard: XP, level, badges, skill inventory,
module gating status, and a personalized next-step recommendation.

---

## Step 1 — Cargar archivos

Lee `tutor-session.json` y `tutor-progress.json` del workspace.
Si no existen: indica que no hay sesión activa y sugiere `tutor-setup`.

---

## Step 2 — Calcular métricas derivadas

**Desde `tutor-progress.json`:**
- Nivel actual y nombre (ver tabla en `gamification-system.md`)
- XP hasta el siguiente nivel: `next_threshold - xp`
- Barra de progreso: `filled = round((xp - current_threshold) / (next_threshold - current_threshold) * 10)` bloques de 10
- Precisión en quizzes: `correct_answers / (quizzes_completed * avg_questions_per_quiz * 100)`
  → Si `quizzes_completed` es 0, muestra "Sin quizzes aún"

**Desde `tutor-session.json`:**
- Módulos completados vs total
- Módulo actual: nombre + conceptos restantes
- Módulos bloqueados: cuántos y cuál es el próximo desbloqueado al aprobar el quiz actual
- Progreso global: `(completed_modules / total_modules) * 100`

---

## Step 3 — Renderizar el dashboard

```
╔══════════════════════════════════════════════════╗
║          🎓 PANEL DE PROGRESO — CLAUDE TUTOR      ║
╚══════════════════════════════════════════════════╝

👤 Nivel [N]: [Nombre] [Icono]
⚡ XP: [X] pts  →  [N] pts para [Siguiente nivel]
[████████░░] [X]% hacia [Siguiente nivel]

📚 Tema: [Topic]
🏗️ Proyecto: [project_anchor]
🗺️ Ruta de aprendizaje ([X]% completada):
   ✅ Módulo 1: [Nombre]  (Quiz: ✓ 85%)
   🔵 Módulo 2: [Nombre]  (En progreso — concepto [X/Y])
   🔒 Módulo 3: [Nombre]  (Se desbloquea al aprobar quiz M2)
   🔒 Módulo 4: [Nombre]  (Bloqueado)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 Estadísticas
   Lecciones completadas:   [N]
   Quizzes realizados:      [N]
   Precisión en quizzes:    [X]%
   Racha actual:            [N] sesiones 🔥

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🏅 Habilidades Dominadas ([N]):
   [✓] [Habilidad 1]  — desbloqueada en Módulo 1
   [✓] [Habilidad 2]  — desbloqueada en Módulo 2
   [🔒] [Habilidad 3] — se desbloquea al completar Módulo 3
   [🔒] [Habilidad 4] — se desbloquea al completar Módulo 4

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🏆 Logros ([N_desbloqueados]/[N_total]):
   [🏅] [Badge desbloqueado] — [descripción]
   [🏅] [Badge desbloqueado] — [descr