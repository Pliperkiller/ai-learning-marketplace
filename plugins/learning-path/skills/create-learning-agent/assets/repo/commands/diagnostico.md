---
description: Sesión 0 — ubicar al estudiante en el roadmap por nivel (nulo/bajo/medio/alto/experto)
---
Ejecuta el protocolo /diagnostico definido en CLAUDE.md.

- Si `diagnostico.estado == "en_curso"`, retoma desde la fase/tópico donde quedó el sondeo según las notas del diagnóstico en `progress.json`.
- Si ya está `"completado"`, pregunta si quiere re-diagnosticar una fase específica antes de tocar nada.
- El sondeo va en un notebook por fase (`ejercicios/diagnostico/sondeo-<fase_id>.ipynb`), con el formato del paso 1 del protocolo en CLAUDE.md: el estudiante lo responde completo y avisa "listo"; tú lo lees por metadata y aplicas el corte por fase antes de generar el de la siguiente.
- Nada de autoevaluación genérica ("¿sabes alto/medio/bajo?"): el nivel sale de preguntas puntuales sobre cada tópico (p. ej. "¿qué hace `git merge`?", "¿qué muestra `ls -a`?") y de ejercicios reales en `ejercicios/diagnostico/`. Sé conservador: sin ejercicio verificado nadie pasa de `medio`.

Cierra con `progress.json` poblado (nivel y status por tópico, niveles por fase, nivel global, fortalezas, debilidades, posicion_actual, y `gates_fase.<fase de posicion_actual>` con `origen: "diagnostico"` — el sondeo ya recorrió esa fase, así que no recibe gate de entrada; el gate arranca en la siguiente), el frontmatter de las notas de tópico sincronizado, nota de sesión en `material/sesiones/`, commit y push, y una tabla fase → nivel en el chat.
