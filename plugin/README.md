# Claude Tutor 🎓

**Tu tutor personal impulsado por Claude — gamificado, práctico y basado en tu material de NotebookLM.**

Claude Tutor transforma cualquier conjunto de conocimientos en una experiencia de aprendizaje
estructurada, interactiva y adictiva. Trae tu material de NotebookLM (o cualquier fuente),
y Claude construye una ruta de aprendizaje personalizada con lecciones didácticas, quizzes
adaptativos y un sistema de progreso con XP, niveles y badges.

---

## ¿Cómo funciona?

1. **Carga tu material**: Exporta contenido de NotebookLM (notas, transcripciones, resúmenes)
   y pégalo en el chat, o sube el archivo directamente.
2. **Configura tu ruta**: El tutor analiza el material, pregunta tu nivel y objetivo,
   y genera un plan de estudio modular.
3. **Aprende**: Sesiones de lección guiadas con explicaciones claras, analogías y ejemplos reales.
4. **Pon a prueba**: Quizzes adaptativos que te desafían sin aplastarte.
5. **Sube de nivel**: Gana XP, desbloquea badges y avanza por tu ruta.

---

## Skills incluidas

| Skill | Cómo activarla | Qué hace |
|-------|---------------|----------|
| **tutor-setup** | "Quiero aprender sobre...", "configura el tutor", "carga este material" | Configura la sesión: carga material, perfil del alumno, ruta de aprendizaje |
| **learn** | "empecemos", "siguiente lección", "continuar", "explícame" | Entrega una lección completa con hook, concepto, práctica y check |
| **quiz** | "quiz", "ponme a prueba", "reto", "evalúame" | Genera un quiz adaptativo con feedback detallado y XP |
| **my-progress** | "mi progreso", "mis puntos", "badges", "cómo voy" | Muestra el dashboard completo: XP, nivel, badges, ruta |

## Agentes incluidos

| Agente | Cuándo se activa | Qué hace |
|--------|-----------------|----------|
| **tutor** | Sesión completa end-to-end | Setup + lección + quiz en una sola sesión autónoma |

---

## Sistema de Gamificación

### Niveles
| Nivel | Nombre | XP |
|-------|--------|----|
| 1 | 🌱 Novato | 0 |
| 2 | 📖 Aprendiz | 200 |
| 3 | ⚙️ Practicante | 500 |
| 4 | 🔬 Experto | 1,000 |
| 5 | 🎯 Maestro | 2,000 |
| 6 | 👑 Leyenda | 4,000 |

### XP por actividad
- Lección completada: **+75 XP**
- Quiz perfecto (100%): **+150 XP**
- Completar un módulo: **+50 XP bonus**
- Completar toda la ruta: **+200 XP bonus**

### Badges destacados
🌱 Primera Semilla · 🔥 En Racha · ⭐ Quiz Perfecto · 📦 Módulo Conquistado · 👑 Ruta Completada

---

## Archivos de sesión

El tutor guarda el progreso en tu carpeta de trabajo:
- `tutor-session.json` — ruta de aprendizaje, módulos, estado
- `tutor-progress.json` — XP, nivel, badges, racha

Estos archivos persisten entre sesiones. Nunca perderás tu avance.

---

## Integración con NotebookLM

No existe una API directa de NotebookLM, por lo que el flujo recomendado es:

1. En NotebookLM: copia el contenido relevante (notas, resúmenes, transcripciones del audio overview)
2. En Cowork: di "configura el tutor" y pega el contenido
3. Claude construye la ruta basándose en ese material como fuente de verdad

> Si tienes la CLI skill de conexión con NotebookLM instalada, puedes usarla para exportar
> el contenido automáticamente antes de invocar `tutor-setup`.

---

## Flujo de uso típico

```
Usuario: "Quiero aprender sobre machine learning, aquí está mi material de NotebookLM: [...]"
→ tutor-setup: configura la ruta de 6 módulos

Usuario: "Empecemos"
→ learn: Módulo 1, Lección 1 — "¿Qué es el aprendizaje automático?"

Usuario: "quiz"
→ quiz: 3 preguntas sobre Módulo 1, +100 XP

Usuario: "mi progreso"
→ my-progress: dashboard con XP, nivel Aprendiz, badge Primera Semilla
```
