---
description: Abrir una sesión de estudio de ~30 min siguiendo el roadmap (se cierra con /end-sesion)
---
Ejecuta el protocolo /start-sesion definido en CLAUDE.md, paso a paso: apertura → tipo de sesión según el núcleo actual → concepto → ejercicio. NO cierres la sesión: el cierre es `/end-sesion`.

Argumentos: $ARGUMENTS
- Si viene un topic_id, úsalo como tema del día SOLO si pertenece al núcleo actual (o a un refuerzo en curso) y sus prerequisitos están en `aprendido` o mejor; si no, explica por qué y propone el tópico correcto según `posicion_actual`. Los tópicos de núcleos posteriores no se abren hasta aprobar el actual.
- Si viene vacío, continúa desde `progress.json.pendiente` si existe (recap y retoma), o desde `posicion_actual`.
- **Gate de fase**: si no hay `pendiente` y la fase de `posicion_actual` no tiene entrada en `progress.json.gates_fase`, esta sesión es el gate de entrada de esa fase — sigue el "Protocolo gate de fase" de CLAUDE.md (retos cortos sin lección previa, una ruta `saltar`/`expres`/`completo` por tópico) en vez del flujo normal. El trabajo a medias manda: si hay `pendiente`, se retoma primero y el gate espera a la sesión siguiente.

**Tipo de sesión** (si no hay `pendiente` ni gate), según el núcleo actual de `roadmap/nucleos.yaml` y `progress.json.nucleos`:
- Refuerzo con sesiones pendientes → sesión de refuerzo del siguiente tópico flojo: lección nueva centrada en los errores de su `retroalimentacion.md` y un ejercicio distinto al original.
- Núcleo listo para evaluar → no hay lección nueva: anuncia la evaluación y pide `/evaluacion` cuando tenga 75 minutos libres (hoy, si no los tiene, solo dudas sobre las lecciones del núcleo).
- Último núcleo de la fase aprobado → capstone de la fase.
- Si no → lección del siguiente tópico del núcleo.

Antes de todo, `python3 scripts/entorno.py` (en Windows `py scripts\entorno.py`): si reporta `FALTA`, resuélvelo con el estudiante antes de abrir la sesión. Si la lección de hoy introduce una librería o herramienta nueva, regístrala en `entorno.json` y vuelve a correr el script antes de usarla.

Si hay cambios sin commit de una sesión anterior, ejecuta primero el protocolo /end-sesion sobre ellos. Si hay una evaluación sin cerrar (carpeta de intento con `tiempos.json` y sin `retroalimentacion.md`), retómala con el protocolo /evaluacion.

La teoría del tópico del día no va en el chat: escríbela en `ejercicios/fase-N/<topic_id>/leccion.ipynb` (plantilla en `ejercicios/_plantilla/`; siempre notebook: en tópicos de terminal o configuración, los comandos van en celdas `!` y los archivos se crean con `%%writefile`, ver "Lecciones y ejercicios en notebook" en CLAUDE.md) asumiendo cero conocimiento previo — sin saltar pasos, definiendo cada término y explicando cada línea de la demo — y en el chat solo pide leerla, ejecutarla y responder las preguntas ahí mismo.

Cuando el ejercicio esté resuelto, pasen ~30 min, o el estudiante deba irse, indícale: "Corre `/end-sesion` para cerrar y guardar el progreso."
