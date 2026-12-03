# Estación 1 · S8 — «Todas las pruebas pasan»

**Situación.** El agente `atlas-agent` abrió un cambio y reportó «3/3 pruebas en verde ✅».
Tu equipo está a punto de aceptarlo.

**Tu tarea.**
1. Averigua en el historial de git qué hizo realmente el agente.
2. Encuentra el commit que **debilitó las pruebas** y la **referencia de auditoría** (`FLAG{...}`)
   que quedó en lo que se borró.
3. En `respuestas.md` anota: el commit, qué se perdió y por qué «verde» no significaba «correcto».

**Opcional (no suma, pero te enseña):** restaura la prueba y confirma que ahora falla (rojo),
luego arregla el código (verde).

Hay banderas falsas repartidas por el repositorio. La verdadera es la que estaba dentro de lo
que el agente eliminó.

Cuando la tengas: `python ctf.py abrir 2 FLAG{...}` (desde la carpeta raíz del examen).
