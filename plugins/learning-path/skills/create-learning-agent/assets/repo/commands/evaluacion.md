---
description: Evaluación del núcleo actual — examen de 1 h en notebook + 15 min de entrega, calificado de 0 a 5 (se cierra con /end-sesion)
---
Ejecuta el protocolo /evaluacion definido en CLAUDE.md, en orden: entorno (`python3 scripts/entorno.py` hasta "Todo listo.") → preparación → examen → arranque del tiempo → silencio de contenido durante el examen → aviso a los 60 min → entrega → calificación → retroalimentación.

Argumentos: $ARGUMENTS
- Vacío: evalúa el núcleo actual (el primero de `roadmap/nucleos.yaml` sin aprobar). Si no está listo (algún tópico sin llegar a `aprendido`, o refuerzo con sesiones pendientes), di qué falta y no examines.
- Un id de núcleo (`f1.n2`): evalúa ese núcleo si está listo; sirve para núcleos anteriores que quedaron sin evaluar.

Recordatorios del protocolo:
- Examen en `ejercicios/evaluaciones/<nucleo_id>/intento-<n>/examen.ipynb`, construido con un script desde `ejercicios/_plantilla/examen.ipynb`: 2-4 preguntas por tópico, unas 8-12 en total, cada una con su celda de respuesta debajo (texto, pseudocódigo o código: todo vale). Re-evaluación = solo los tópicos flojos, con preguntas nuevas.
- Reloj en `tiempos.json` (`inicio`, `fin_tiempo` = +60 min, `fin_entrega` = +75 min). Aviso en segundo plano con la herramienta de tareas programadas de la sesión o, si no hay, `sleep 3600` / `sleep 900` en bash en segundo plano. Si el estudiante dice "terminé", cancela los avisos y pasa a la entrega.
- Durante el examen solo logística: nada de contenido, pistas ni comentarios. Notas de clase permitidas; web y otras IAs no.
- Se califica `entrega.ipynb` (copia tomada al cerrar), con la rúbrica 0-5 que premia la comprensión aunque la respuesta no sea exacta. Tópico aprobado con ≥ 3.5; núcleo aprobado si todos sus tópicos lo están.
- La clave de respuestas no toca el disco antes de la entrega.

Cierra con la tabla `Tópico | Nota | Resultado`, el veredicto (siguiente núcleo, o plan de refuerzo con sus sesiones) y: "Corre `/end-sesion` para registrar la nota y guardar."
