---
name: tutor-setup
description: >
  Use this skill when the user wants to start a new tutoring session, load study material,
  configure a new subject, or says things like "quiero aprender sobre", "configura el tutor",
  "nueva sesión de estudio", "carga este material", "cargar contenido de NotebookLM",
  "empieza el tutor", "quiero estudiar", "set up tutor", "nuevo tema", "start tutor".
  Also trigger when the user pastes or uploads content from NotebookLM to use as learning source.
metadata:
  version: "0.4.0"
---

# Skill: tutor-setup

Configure a new tutoring session for a specific learner. Bootstrap the full learning environment:
learner identity, topic, material, profile, project anchor, and modular learning path.
Save everything to the multi-learner workspace so all other skills can operate per-learner.

---

## Step 0 — Identificar al aprendiz

Antes de cualquier configuración, determinar **quién** es el aprendiz. Esto permite que múltiples personas usen el plugin en la misma máquina con progresos independientes.

**0.1.** Leer `<workspace>/tutor-learners.json`.

**Si no existe:** preguntar:
> "Para personalizar tu experiencia, ¿cómo te llamás? (Ejemplo: Luis, Andrea, Profe Marta)"

Crear `tutor-learners.json` con:
```json
{
  "version": 1,
  "active_learner": "<slug>",
  "learners": [
    {"id": "<slug>", "name": "<nombre>", "created_at": "<hoy>", "is_default": true}
  ]
}
```
Donde `<slug>` es el nombre en kebab-case ASCII (ej: "Luis" → `luis`, "Andrea P." → `andrea-p`).

**Si existe con un solo aprendiz:** preguntar:
> "Detecté que estás registrado como [name]. ¿Sos vos, o querés crear otro perfil (ej: para alguien más)?"
- Si confirma: usar ese `learner.id` como `active_learner`.
- Si pide otro: agregar nuevo learner al array, setear `active_learner`.

**Si existe con varios:** mostrar la lista con `AskUserQuestion`:
> "¿Quién va a configurar la nueva ruta?"
Opciones: cada `learner.name` + opción "Crear nuevo perfil".

**0.2.** Una vez decidido, persistir `active_learner` en `tutor-learners.json`. A partir de acá, todas las operaciones del setup son del aprendiz activo.

---

## Step 1 — Bienvenida y orientación

Saludá al aprendiz por su nombre. Explicá en 2-3 líneas:
- Van a configurar SU tutor personal con material que elijan
- El tutor enseña dialogando, no monologando
- Al final tendrán una ruta y un proyecto real como hilo conductor

Si ya hay rutas guardadas para este aprendiz en `tutor-sessions-index.json` (filtrar por `learner_id == active_learner`), avisá:
> "[Nombre], detecté [N] ruta(s) tuyas guardadas. Si querés continuar una existente, decime 'continuar'. Si vamos a crear una nueva, seguimos."

---

## Step 2 — Recopilar el material fuente

Pedí material de NotebookLM. Aceptá cualquier forma:
- Texto pegado (notas, transcripciones, fragmentos)
- Archivo subido (PDF, DOCX, TXT)
- Notebook de NotebookLM via MCP `notebooklm-bridge` (preferido si está disponible)
- Solo el tema (si no hay material previo)

Confirmá: "Perfecto, tengo [N caracteres / N páginas] de material sobre [tema]." Extraé el resumen y guardalo como `material_summary`.

---

## Step 3 — Diagnóstico del aprendiz

Tres preguntas vía `AskUserQuestion` o widget de elicitación:

**P1 — Nivel actual:** Nunca lo toqué / Nociones básicas / Intermedio / Avanzado
**P2 — Objetivo:** Panorama / Aplicarlo en proyecto / Examen-cert / Dominio profundo
**P3 — Para qué:** Trabajo / Académico / Personal / Para enseñar

Mapeá P1 a `student_classification`:
- "Nunca lo toqué" / "Nociones básicas" → `principiante`
- "Intermedio" → `intermedio`
- "Avanzado" → `avanzado`

---

## Step 4 — Definir el Proyecto Ancla

Texto libre:
> "¿Hay un proyecto concreto donde querés aplicar esto? Si no, te propongo uno."

Si no hay, propone uno alineado al tema/nivel/objetivo. Confirmá. Guardá como `project_anchor: { name, description }`.

---

## Step 5 — Generar la Ruta de Aprendizaje

Genera 4–7 módulos. Cada módulo:
- `id` (M1, M2…), `name` accionable
- `concepts`: array de objetos `{id, name, status: "pending"}`
- `skill`: habilidad concreta al cerrar el módulo
- `anchor_link`: cómo conecta con el proyecto
- `unlock_threshold: 70`
- `status`: `"unlocked"` para M1, `"locked"` para el resto

Presentá la ruta como tabla: # / Módulo / Conceptos / Skill al terminar / Conexión con [proyecto].

---

## Step 6 — Confirmar antes de guardar

> "[Nombre], ¿ajustamos algo de la ruta o vamos a guardar y arrancar?"

Iterá si pide cambios. Cuando confirme, pasá al Step 7.

---

## Step 7 — Persistir al sistema multi-aprendiz × multi-sesión

**Estructura:**
```
<workspace>/
├── tutor-learners.json
├── tutor-sessions-index.json
└── tutor-sessions/
    └── <learner_id>/
        └── <session_id>/
            ├── session.json
            └── progress.json
```

**7.1. Generar `session_id`** (slug ASCII kebab-case del tema). Ej: "React Native con Expo" → `react-native`. Si ya existe colisión dentro del mismo aprendiz, sufijar (`react-native-2` o con anchor).

**7.2. Crear `tutor-sessions/<learner_id>/<session_id>/session.json`** con:
```json
{
  "session_id": "<slug>",
  "learner_id": "<learner_slug>",
  "topic": "...",
  "created_at": "<hoy>",
  "material_summary": "...",
  "source": {...},
  "learner_profile": { "student_classification": "...", "raw_level": "...", "goal": "...", "usage": "..." },
  "project_anchor": { "name": "...", "description": "..." },
  "learning_path": [ ... ]
}
```

**7.3. Crear `tutor-sessions/<learner_id>/<session_id>/progress.json`** con:
```json
{
  "session_id": "<slug>",
  "learner_id": "<learner_slug>",
  "currentModule": "M1",
  "currentConcept": "c1",
  "xp": 0,
  "level": 1,
  "level_name": "Novato",
  "level_icon": "🌱",
  "completed_modules": [],
  "completed_concepts": [],
  "badges": [
    {"id": "explorer", "name": "Explorador", "icon": "🗺️", "category": "inicio", "unlocked_at": "<hoy>", "reason": "Configuró su ruta"}
  ],
  "streak": 1,
  "last_session": "<hoy>",
  "session_log": [
    {"date": "<hoy>", "event": "Sesión configurada vía tutor-setup", "details": "..."}
  ],
  "next_action": { "module": "M1", "concept": "c1", "task": "Arrancar primera lección" }
}
```

**7.4. Actualizar `tutor-sessions-index.json` (version 2):**

Si no existe:
```json
{
  "version": 2,
  "active_session_per_learner": {},
  "sessions": []
}
```

Agregar entrada al array `sessions`:
```json
{
  "id": "<session_slug>",
  "learner_id": "<learner_slug>",
  "topic": "...",
  "project_anchor_name": "...",
  "created_at": "<hoy>",
  "last_session_at": "<hoy>",
  "current_module": "M1",
  "module_count": <N>,
  "modules_completed": 0,
  "xp": 0,
  "level": 1,
  "level_name": "Novato",
  "level_icon": "🌱",
  "streak": 1,
  "session_dir": "tutor-sessions/<learner_slug>/<session_slug>"
}
```

Y setear `active_session_per_learner[<learner_id>] = <session_id>`.

---

## Step 8 — Cierre y handoff

Resumen al aprendiz:
- Ruta `<topic>` guardada en `tutor-sessions/<learner>/<slug>/`
- Badge desbloqueado: 🗺️ Explorador
- Aprendiz activo: `<name>`

Ofrecé arrancar:
> "[Nombre], ¿arrancamos M1 ahora? Decime 'empecemos'."
