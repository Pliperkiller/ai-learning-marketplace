# Ejercicios

Estructura: `ejercicios/fase-N/<topic_id>/NN-slug/` — cada ejercicio con su
`enunciado.md` y los archivos que apliquen (esqueleto, tests, datos).
`ejercicios/diagnostico/` guarda los micro-ejercicios de la sesión 0, y
`ejercicios/evaluaciones/<nucleo_id>/intento-<n>/` cada examen de núcleo:
`examen.ipynb`, tu `entrega.ipynb`, `tiempos.json` y `retroalimentacion.md`.

El tutor los genera en sesión siguiendo `_plantilla/`. Tus soluciones viven
aquí mismo y se versionan con el repo: son tu evidencia de avance.

Convenciones: el `enunciado.md` (en español) trae un **paso a paso** con los
archivos exactos, dónde crearlos y los comandos a ejecutar; el **código** —
variables, funciones, docstrings, comentarios — va siempre **en inglés**.

Cada tópico guarda además su lección en `fase-N/<topic_id>/leccion.md` o
`leccion.ipynb` (notebook cuando el tópico se aprende ejecutando Python): el
contenido que el tutor te deja para leer, con las preguntas que respondes
en el chat. Las lecciones de refuerzo van en `refuerzo-<k>/` dentro del tópico.
