# Sistema de Gamificación — Claude Tutor

## Tabla de Niveles y XP

| Nivel | Nombre      | XP Requerido | Icono |
|-------|-------------|-------------|-------|
| 1     | Novato      | 0           | 🌱    |
| 2     | Aprendiz    | 200         | 📖    |
| 3     | Practicante | 500         | ⚙️    |
| 4     | Experto     | 1,000       | 🔬    |
| 5     | Maestro     | 2,000       | 🎯    |
| 6     | Leyenda     | 4,000       | 👑    |

To calculate level from XP: find the highest row where `xp >= XP Requerido`.
To calculate progress to next level: `(xp - current_threshold) / (next_threshold - current_threshold)`

## XP por Actividad

| Actividad                        | XP      |
|----------------------------------|---------|
| Completar una lección            | +75     |
| Bonus por preguntas interesantes | +25     |
| Quiz — respuesta correcta        | +20     |
| Quiz — 100% correcto             | +150 total |
| Quiz — 80-99% correcto           | +100 total |
| Quiz — 60-79% correcto           | +60 total  |
| Quiz — 40-59% correcto           | +30 total  |
| Quiz — <40% correcto             | +15 total  |
| Completar un módulo entero       | +50 bonus |
| Completar toda la ruta           | +200 bonus |

## Badges

### Badges de Inicio
| Badge | Nombre | Condición |
|-------|--------|-----------|
| 🌱 | Primera Semilla | Completar la primera lección |
| 🎯 | Primer Reto | Completar el primer quiz |
| 🗺️ | Explorador | Configurar una ruta de aprendizaje |

### Badges de Consistencia
| Badge | Nombre | Condición |
|-------|--------|-----------|
| 🔥 | En Racha | 3 sesiones consecutivas |
| ⚡ | Imparable | 7 sesiones consecutivas |
| 🌊 | Flujo Total | 14 sesiones consecutivas |

### Badges de Rendimiento
| Badge | Nombre | Condición |
|-------|--------|-----------|
| ⭐ | Quiz Perfecto | 100% en un quiz |
| 🎖️ | Precisión Elite | 90%+ de promedio en 5 quizzes |
| 🏆 | Campeón del Quiz | 100% en 3 quizzes seguidos |

### Badges de Progreso
| Badge | Nombre | Condición |
|-------|--------|-----------|
| 📦 | Módulo Conquistado | Completar el primer módulo |
| 🗓️ | Maratón | Completar 5 módulos |
| 👑 | Ruta Completada | Completar todos los módulos de una ruta |

### Badges de Nivel
| Badge | Nombre | Condición |
|-------|--------|-----------|
| 📖 | Aprendiz | Alcanzar nivel 2 |
| ⚙️ | Practicante | Alcanzar nivel 3 |
| 🔬 | Experto | Alcanzar nivel 4 |
| 🎯 | Maestro | Alcanzar nivel 5 |
| 👑 | Leyenda | Alcanzar nivel 6 |

## Racha (Streak)

- Increment `streak` by 1 each session where a lesson or quiz is completed
- Reset `streak` to 0 if `last_session` is more than 48 hours ago
- Display streak prominently: "🔥 Racha de [N] días"

## Progress Bar Display

For terminal/text rendering, use block characters:
- Full: `█`
- Empty: `░`
- Total width: 10 blocks
- Formula: `filled = round(progress * 10)`

Example: 60% → `[██████░░░░]`
