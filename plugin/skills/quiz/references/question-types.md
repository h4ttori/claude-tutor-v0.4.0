# Tipos de Preguntas para Quiz — Claude Tutor

## Principios de diseño de preguntas

- Every question must be answerable using the provided material (no out-of-scope trivia)
- Distractors (wrong answers) must be plausible — not obviously silly
- Questions should test UNDERSTANDING, not just memorization
- At least 30% of questions should require applying knowledge to a new scenario

---

## Tipo 1: Selección Múltiple (Multiple Choice)

**Formato:**
```
⭐⭐ Pregunta: ¿Cuál es el propósito de [concept]?

A) [Correct answer — substantive, specific]
B) [Plausible distractor — common misconception]
C) [Plausible distractor — partially true but incomplete]
D) [Plausible distractor — sounds technical but wrong]

Tu respuesta:
```

**Reglas para distractores:**
- Never use "Todas las anteriores" or "Ninguna de las anteriores" as options
- Distractors should reflect actual misconceptions learners have
- All options should be similar in length and grammatical structure
- Correct answer should not always be the longest option

**Niveles:**
- ⭐ Básico: Recall or simple identification
- ⭐⭐ Intermedio: Understanding or comparison
- ⭐⭐⭐ Avanzado: Analysis, prediction, or edge case

---

## Tipo 2: Pregunta Abierta / Reflexión

**Formato:**
```
💭 Pregunta de reflexión:

Explica con tus propias palabras: ¿Cómo funciona [concept] y por qué importa
en el contexto de [real-world scenario]?

(No hay respuesta única correcta — evalúo la calidad de tu razonamiento)
```

**Cómo evaluar:**
- Give full credit if the core mechanism is correctly described
- Give partial credit if the direction is right but details are missing
- Give no credit only if fundamentally wrong
- Always explain what a strong answer would include

---

## Tipo 3: Caso Práctico (Scenario)

**Formato:**
```
🔧 Caso práctico:

Imagina que eres [role] en [company/context].
Situación: [describe a problem or decision point]

¿Qué harías y por qué? Considera [specific constraints].
```

**Evaluación:**
- Correct approach: the material-backed solution
- Accept any answer that demonstrates correct application of the underlying principle
- Point out better alternatives even when the answer is acceptable

---

## Tipo 4: Verdadero / Falso con Justificación

**Formato:**
```
✓/✗ Verdadero o Falso:

"[Statement — true or false, with a subtle nuance]"

Tu respuesta: ¿Verdadero o Falso? Justifica en una oración.
```

**Reglas:**
- Never use trivially obvious statements
- The statement should capture a common misconception or a nuanced truth
- Always require a one-line justification — no bare True/False accepted

---

## Tipo 5: Síntesis (Mastery Level Only)

**Formato:**
```
🔗 Pregunta de síntesis:

Acabas de aprender sobre [Module 1 concept] y [Module 2 concept].
¿Cómo se relacionan? ¿En qué situación usarías uno vs. el otro?
¿Qué pasa cuando interactúan?
```

**Use only when:**
- At least 2 modules have been completed
- User's level is Practicante or higher
- Goal is mastery or exam prep

---

## Mezcla recomendada por objetivo

| Objetivo | MC | Abierta | Caso | V/F | Síntesis |
|----------|----|---------|----|-----|---------|
| Panorama general | 3 | 1 | 0 | 0 | 0 |
| Aplicación práctica | 2 | 0 | 2 | 0 | 0 |
| Examen / certificación | 4 | 0 | 0 | 1 | 0 |
| Dominio | 2 | 0 | 2 | 0 | 1 |

---

## Feedback después de respuesta incorrecta

Structure your correction as:
1. "La respuesta correcta es [X]."
2. "Esto es porque [explanation grounded in material]."
3. "Una forma de recordarlo: [mnemonic or analogy]."
4. "La opción que elegiste ([Y]) es un error común porque [explain why it's wrong]."

Never just say "Incorrecto." Always teach through the mistake.
