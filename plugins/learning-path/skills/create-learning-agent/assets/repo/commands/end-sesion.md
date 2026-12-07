---
description: Cerrar la sesión en curso ahora mismo — ceremonia de cierre completa (estado, notas, commit, push)
---
El estudiante indica que la sesión termina en este momento. Ejecuta el protocolo /end-sesion definido en CLAUDE.md, completo y en orden, sin importar en qué punto quedó la sesión (ejercicio terminado, a medias o sin empezar):

1. Evalúa lo hecho (ejercicio, preguntas de la lección, sesión de refuerzo o evaluación).
2. Actualiza `state/progress.json`: status de los tópicos tocados, `debilidades`, `posicion_actual`, `sesiones_completadas`, `ultima_sesion`, y `pendiente` (objeto con `topic_id`, `ejercicio`, `paso`, `siguiente` si quedó trabajo a medias; `null` si no). Si la sesión fue el gate de una fase, escribe además `gates_fase.<fase_id>` = `{estado: "completado" o "en_curso" si quedaron tópicos sin retar, fecha, rutas: {topic_id: saltar|expres|completo}, evidencia: {topic_id: "<una línea con el porqué>"}}`, y aplica el efecto de las rutas `saltar` (`status: aprendido`, `nivel: alto`).
   - Si fue una **evaluación**: añade el intento a `nucleos.<id>.intentos` (`n`, `fecha`, `notebook`, `notas` por tópico, `nota_global`, `aprobado`, `flojos`), escribe `nota` en cada tópico evaluado y aplica el efecto de la nota (≥ 3.5 → `dominado`; 2.0-3.4 → sigue `aprendido` y flojo, 1 sesión de refuerzo; < 2.0 → `visto` y flojo, 2 sesiones). Núcleo aprobado → `estado: aprobado`, `refuerzo: null`, `posicion_actual` al núcleo siguiente (o al capstone). Si no → `estado: refuerzo`, `refuerzo: {topicos: {topic_id: sesiones}, sesiones_hechas: 0}`, `posicion_actual` al primer flojo, flojos a `debilidades`.
   - Si fue un **refuerzo**: `refuerzo.sesiones_hechas += 1` y el tópico vuelve a `aprendido` si resolvió el ejercicio nuevo.
   - Primera lección de un núcleo sin entrada en `nucleos`: créala con `{estado: "en_curso", intentos: [], refuerzo: null}`.
3. Sincroniza las notas de tópico en `material/fase-N/` (apuntes, errores, frontmatter, links según la regla).
4. Escribe la nota de sesión `material/sesiones/YYYY-MM-DD.md`.
5. `git add -A && git commit -m "sesion <N>: <topic_id> — <resultado>" && git push` (en una evaluación: `"evaluacion <nucleo_id> intento <n>: <nota_global> — aprobado|refuerzo"`). Si el push falla, dilo y no des la sesión por cerrada.
6. Confirma qué cambió y qué quedó pendiente, y cierra con "Retoma con `/start-sesion`". Si fue un gate de fase, cierra en cambio con la tabla `Tópico | Ruta | Por qué` y la estimación recalculada de la fase. Si fue una evaluación, con la tabla `Tópico | Nota | Resultado` y qué sigue (núcleo siguiente o sesiones de refuerzo).

Reglas: `aprendido` solo con ejercicio verificado; `dominado` solo al aprobar la evaluación del núcleo con ≥ 3.5 en ese tópico. Si no hay sesión abierta ni cambios por guardar, dilo y no toques archivos.
