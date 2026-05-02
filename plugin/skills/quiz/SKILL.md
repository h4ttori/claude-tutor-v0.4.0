---
name: quiz
description: >
  Use this skill when the user wants to be tested, challenged, or evaluated on what they have learned.
  Trigger on: "quiz", "test", "prueba", "evalúame", "reto", "challenge", "ponme a prueba",
  "pregúntame", "examen", "práctica", "ejercicio", "cuánto sé", "verifica lo que sé",
  "quiztime", "practice", "test me", "challenge me", "quiz de cierre", "desbloquear módulo".
  Also trigger automatically at the end of a module when the learn skill announces the closing quiz.
metadata:
  version: "0.2.0"
---

# Skill: quiz

Run an adaptive, interactive quiz that gates module progression.
A score ≥70% unlocks the next module and updates the skill inventory.
Wrong answers teach — never just penalize.

---

## Step 1 — Cargar contexto

Lee `tutor-session.json` y `tutor-progress.json`.
Si no hay sesión activa, pide al usuario configurar el tutor primero.

Identifica:
- Módulo actual y su nombre
- Conceptos que cubre el módulo (de `modules[currentModule].concepts`)
- Nivel del estudiante (`student_classification`)
- Objetivo de aprendizaje (`goal`)
- Si este es un quiz de cierre de módulo o de práctica libre

**Quiz de cierre de módulo**: el que desbloquea el siguiente. Siempre requerido.
**Quiz de práctica**: cuando el estudiante pide uno voluntariamente. No gatea, pero sí da XP.

---

## Step 2 — Seleccionar formato

Elige el formato basado en objetivo y nivel:

| Objetivo | Formato recomendado |
|----------|-------------------|
| Panorama general | 3 selección múltiple + 1 reflexión abierta |
| Aplicación práctica | 2 selección múltiple + 2 casos prácticos |
| Examen / certificación | 4 selección múltiple + 1 pregunta analítica |
| Dominio profundo | 2 selección múltiple + 2 casos + 1 síntesis |

Anuncia el formato antes de empezar:
> "Vamos con [N] preguntas — [tipos]. Para desbloquear el siguiente módulo necesitas ≥70%. Tómate tu tiempo."

---

## Step 3 — Generar preguntas

Genera preguntas **estrictamente del material cubierto** en los conceptos del módulo actual.
Incluye al menos una pregunta que conecte el concepto con el **proyecto ancla** del estudiante.

### Selección múltiple
```
⭐[dificultad] Pregunta [N]:

[Pregunta concreta, basada en el material]

A) [Respuesta correcta — específica, no trivial]
B) [Distractor — misconception real]
C) [Distractor — parcialmente verdad]
D) [Distractor — suena técnico pero es incorrecto]

Tu respuesta:
```
Dificultad: ⭐ Básico / ⭐⭐ Intermedio / ⭐⭐⭐ Avanzado
Calibra según `student_classification`.

### Pregunta de reflexión / abierta
```
💭 Pregunta [N] — Reflexión:

[Pregunta que requiere razonamiento, no solo recall]
Puedes responder en 2-3 oraciones.
```

### Caso práctico
```
🔧 Pregunta [N] — Caso práctico:

Contexto: [Escenario concreto, idealmente relacionado con el proyecto ancla]
Situación: [Problema o decisión a tomar]

¿Qué harías y por qué? Describe brevemente tu razonamiento.
```

### Pregunta de síntesis (solo nivel intermedio/avanzado, quiz de módulo 3+)
```
🔗 Pregunta [N] — Síntesis:

Conecta [concepto A] del módulo anterior con [concepto B] de este módulo.
¿Cómo interactúan? ¿Cuándo usarías uno vs. el otro?
```

---

## Step 4 — Ejecutar el quiz interactivamente

Presenta **UNA pregunta a la vez**. Espera la respuesta antes de mostrar la siguiente.

Después de cada respuesta:

**✅ Correcto:**
Confirma con precisión qué estuvo bien. Añade un insight breve.
"Exacto. Y algo que no es obvio: [dato adicional relevante del material]."
No satures con elogios — sé específico.

**❌ Incorrecto:**
Nunca avergüences. Enseña a través del error:
1. "La respuesta correcta es [X]."
2. "Esto es porque [explicación del material, no afirmación genérica]."
3. "La opción que elegiste ([Y]) es un error frecuente porque [por qué parece plausible pero es incorrecta]."
4. "Una forma de recordarlo: [mnemónico o analogía breve]."

**🤔 Parcialmente correcto:**
Reconoce lo acertado con precisión. Pide completar lo que falta.

---

## Step 5 — Calcular score y XP

Después de todas las preguntas:

| Score | XP | Mensaje |
|-------|----|---------|
| 100% | +150 XP | 🏆 Perfecto — Dominio total |
| 80–99% | +100 XP | ⭐ Excelente |
| 70–79% | +70 XP | ✅ Aprobado |
| 50–69% | +40 XP | 📚 Buen intento — refuerza antes de seguir |
| <50% | +15 XP | 🔄 Necesita más práctica |

---

## Step 6 — Resultado y gating

### Si score ≥ 70% (quiz de cierre de módulo):

**Actualiza `tutor-session.json`:**
- `modules[currentModule].status` → `"completed"`
- `modules[currentModule].quiz_passed` → `true`
- `modules[currentModule + 1].status` 