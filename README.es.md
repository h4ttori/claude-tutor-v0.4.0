# claude-tutor

Convierte a Claude en un tutor personal gamificado que enseña a partir de tu propio material de NotebookLM. Rutas modulares, quizzes, XP, badges y soporte para múltiples aprendices en la misma máquina.

**Versión 0.4.0** · Plugin para [Claude Cowork](https://claude.ai/download).

---

## Qué hace

- **Aprende con TU material:** conecta a NotebookLM y usa tus notebooks como fuente. El tutor saca el contenido y arma una ruta de aprendizaje a tu medida.
- **Sesiones interactivas, no monólogos:** el tutor enseña dialogando — explica un concepto, te pide que lo apliques, evalúa, y avanza solo si demostraste comprensión.
- **Proyecto ancla:** cada ruta se conecta a un proyecto real tuyo. Las lecciones aterrizan en algo concreto que estás construyendo.
- **Gamificación:** XP por concepto cerrado, niveles (Novato → Leyenda), badges por hitos, racha de días seguidos, quizzes con threshold del 70% para desbloquear el siguiente módulo.
- **Multi-aprendiz × multi-sesión:** vos podés tener varias rutas (RN, Python, AWS), y otras personas (tu hija, tu equipo) pueden usar la misma máquina con progresos totalmente aislados.

## Skills incluidas

| Skill | Trigger típico |
|-------|---------------|
| `tutor-setup` | "configurar tutor", "quiero aprender sobre X", "cargar este material" |
| `learn` | "empecemos", "siguiente lección", "explicame X", "continuar" |
| `quiz` | "quiz", "test", "evaluame", "ponme a prueba" |
| `my-progress` | "mi progreso", "cuánto XP tengo", "mis badges" |
| `notebooklm-bridge` | "lista mis notebooks", "abrí el notebook X", "pregunta a mi notebook" |

## Requisitos

- **Cowork** (Claude Desktop) instalado: https://claude.ai/download
- **Python 3.10+** en PATH: https://python.org/downloads/
- **Una cuenta de Google con acceso a NotebookLM**

## Instalación

Ver [INSTALL.md](INSTALL.md) para los pasos detallados, o simplemente:

1. Descomprimí este paquete donde quieras.
2. Doble clic en `install.bat` (Windows).
3. Seguí las indicaciones — el instalador resuelve dependencias, login y configuración.
4. Paso manual final: en Cowork, *Settings → Plugins → Add local plugin* y seleccioná `%USERPROFILE%\.claude-tutor\plugin`.

Para desinstalar: `uninstall.bat`.

## Cómo se siente usarlo

```
Usuario:  configurar tutor
Tutor:    Para personalizar, ¿cómo te llamás?
Usuario:  Andrea
Tutor:    Bienvenida Andrea. ¿Qué tema querés aprender?
          (Pegá texto, subí archivo, o cargá un notebook de NotebookLM)
Usuario:  [carga notebook "Curso de Python"]
Tutor:    Tengo material sobre Python. Cuéntame tu nivel actual,
          tu objetivo y un proyecto donde quieras aplicarlo...
          [...arma ruta de 5 módulos, primer módulo desbloqueado...]

Usuario:  empecemos
Tutor:    M1 · Concepto 1 — ¿Qué es una función?
          Antes de explicar: ¿qué sabes ya sobre esto, aunque sea una intuición?
Usuario:  Algo que ejecuta código cuando lo llamás
Tutor:    Bien, pillaste lo central. Te completo el ¿por qué importa?...
          [...sigue el ciclo: explicar → ejemplo → tarea → feedback...]
```

## Estructura del proyecto

Una vez instalado y usado, en tu workspace de Cowork (la carpeta que selecciones) se crea:

```
<workspace>/
├── tutor-learners.json                  ← perfiles de aprendices
├── tutor-sessions-index.json            ← índice de todas las rutas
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

Tus rutas son archivos JSON simples — podés versionarlos en Git, sincronizarlos entre PCs, abrirlos con cualquier editor.

## Licencia / autor

Plugin desarrollado por Luis. Distribuir libremente entre familia, amigos, equipo de estudio.

## Reportar bugs / contribuir

Issues, sugerencias o feedback: contactame por el canal habitual.
