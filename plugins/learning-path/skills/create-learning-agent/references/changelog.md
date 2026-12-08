# Changelog de create-learning-agent

Cada versión trae tres bloques: **Cambios** (qué gana el repo generado), **Huellas** (cómo reconocer esa versión en un repo sin `state/agente.json`) y **Migración** (qué hace `/upgrade-agent` para llevar un repo de la versión anterior a esta). `/upgrade-agent` lo lee desde la skill entrante y aplica las migraciones en cadena, en orden, calculando el efecto neto (un archivo que una versión crea y otra posterior elimina nunca se crea).

**Regla de mantenimiento:** cualquier cambio a `assets/repo/` o a los protocolos del `CLAUDE.template.md` exige subir `metadata.version` en `SKILL.md` y añadir aquí la entrada correspondiente ANTES de empaquetar. Sin entrada en el changelog, los repos existentes no pueden actualizarse a esa versión.

**Vocabulario de las migraciones:** `crear` (el archivo no existe → copiar desde `assets/repo/`), `reemplazar` (existe → sobreescribir con la versión nueva, re-sustituyendo placeholders y re-aplicando personalizaciones), `eliminar`, `añadir clave` (solo si falta; el valor existente nunca se cambia). Las versiones anteriores a 3.0 están reconstruidas a partir de la historia de la skill: si un repo real no cuadra con una huella, gana lo que hay en el repo y el plan lo dice.

---

## 4.4 — 2026-12-08

**Cambios**
- **Toda lección es un notebook (`leccion.ipynb`).** Antes el tutor elegía por tópico: notebook cuando se aprendía ejecutando Python, `leccion.md` cuando el trabajo vivía en la terminal, en configuración o en otro lenguaje. Ahora la lección siempre es interactiva y lo que cambia es el tipo de celda: en tópicos de terminal o configuración, cada comando va en una celda `!` (no `%%bash`, que no existe en Windows) que lo ejecuta y muestra la salida en el notebook, y cada archivo de configuración se crea con `%%writefile <archivo>` (rutas relativas a la carpeta del notebook); los comandos que no pueden correr en una celda (interactivos, servidores) van como bloque en markdown con la salida esperada. Los tópicos conceptuales llevan markdown y código donde aporte. Motivo: el estudiante lee, ejecuta y ve el resultado sin salir de la lección, en el entorno de Jupyter que el repo ya instala desde 4.1.
- Nueva excepción a "la lección se entrega ejecutada": una celda que crearía recursos con costo o cambiaría algo fuera del repo (nube, sistema) no la ejecuta el tutor; queda sin salida, advertida, con la salida esperada en la markdown siguiente, y el estudiante decide.
- Los ejercicios no cambian: el `ejercicio.ipynb` sigue siendo opción para tópicos que se trabajan en Python, y el código de producción sigue en scripts con pytest.
- `ejercicios/_plantilla/leccion.md` se elimina; `ejercicios/_plantilla/leccion.ipynb` gana un ejemplo de celda `%%writefile` y otro de celda `!`. `/start-sesion`, `README.md` y `ejercicios/README.md` hablan solo de `leccion.ipynb`.
- `scripts/validate_repo.py` deja de exigir `ejercicios/_plantilla/leccion.md` y marca como error que sobreviva.

**Huellas**: no existe `ejercicios/_plantilla/leccion.md` y la sección "Lecciones y ejercicios en notebook" de `CLAUDE.md` empieza con "Toda lección es un notebook". Desde 3.0 manda el manifest: esto es solo respaldo.

**Migración desde 4.3**
- `eliminar` `ejercicios/_plantilla/leccion.md`; `reemplazar` `ejercicios/_plantilla/leccion.ipynb`, `CLAUDE.md`, `.claude/commands/start-sesion.md`, `README.md` y `ejercicios/README.md`.
- Una personalización del manifest que ya pasaba todas las lecciones a notebook queda absorbida por esta versión: el plan lo dice y la entrada no se re-aplica (no es conflicto).
- Las lecciones `leccion.md` ya escritas en `ejercicios/fase-*/` son contenido del estudiante: se conservan tal cual y no se convierten. Las lecciones nuevas y las de refuerzo salen en notebook.
- `state/progress.json`: sin cambios de schema (sigue en v4) y sin tocar ningún dato.

---

## 4.3 — 2026-12-08

**Cambios**
- **El sondeo del `/diagnostico` se entrega en notebook.** En vez de 3 preguntas por mensaje en el chat, el tutor genera un notebook por fase, `ejercicios/diagnostico/sondeo-<fase_id>.ipynb` (con `nbformat`, el kernel del repo y sin salidas), con las 2-3 preguntas graduadas (reconocimiento, uso, matiz) de cada tópico de esa fase. Cada pregunta lleva debajo una celda de respuesta con metadata `{"tutor": {"pregunta", "topic_id", "grado"}}`. El estudiante lo responde completo ("no sé" o celda vacía = `no_sabe`) y avisa "listo"; el tutor lo lee por metadata, sin comentar respuestas, y aplica el corte por fase antes de generar el notebook de la siguiente. Motivo: con todas las preguntas de una fase a la vista el estudiante responde a su ritmo y de una sola vez, en vez de ir y venir en el chat, y aprovecha el entorno de Jupyter que el repo ya instala desde 4.1. El diagnóstico sigue sin enseñar, sigue prohibida la autoevaluación y sigue la regla de que sin ejercicio verificado nadie pasa de `medio`.
- `/diagnostico` remite a ese formato.

**Huellas**: el paso 1 del "Protocolo /diagnostico" de `CLAUDE.md` menciona `sondeo-<fase_id>.ipynb`. Desde 3.0 manda el manifest: esto es solo respaldo.

**Migración desde 4.2**
- `reemplazar` `CLAUDE.md` y `.claude/commands/diagnostico.md`.
- Una personalización del manifest que ya movía el sondeo del diagnóstico a notebook queda absorbida por esta versión: el plan lo dice y la entrada no se re-aplica (no es conflicto).
- Si `diagnostico.estado == "en_curso"`, las respuestas ya dadas en el chat se conservan; el siguiente notebook trae solo los tópicos sin sondear.
- `state/progress.json`: sin cambios de schema (sigue en v4) y sin tocar ningún dato.

---

## 4.2 — 2026-12-07

**Cambios**
- El command `/config` pasa a llamarse **`/config-learning-agent`** (archivo `.claude/commands/config-learning-agent.md`). Motivo: `/config` choca con el comando propio de Claude Code del mismo nombre; con el nombre largo no hay ambigüedad sobre cuál se ejecuta. El comportamiento no cambia: mismos ajustes soportados, mismos guardarraíles, mismo registro en `state/agente.json`.
- `CLAUDE.md`, `README.md`, `/upgrade-agent` y las reglas del manifest nombran el command nuevo.
- `scripts/validate_repo.py` exige `config-learning-agent.md` y marca como error un `.claude/commands/config.md` superviviente.

**Huellas**: existe `.claude/commands/config-learning-agent.md` y no existe `config.md`. Desde 3.0 manda el manifest: esto es solo respaldo.

**Migración desde 4.1**
- `eliminar` `.claude/commands/config.md`; `crear` `.claude/commands/config-learning-agent.md`.
- Personalizaciones del manifest cuyo `archivos` incluya `.claude/commands/config.md`: se re-aplican sobre `config-learning-agent.md` y, en el manifest nuevo, la ruta se actualiza en esa entrada (es un cambio de nombre, no un conflicto). Las entradas que solo describen ajustes hechos *con* `/config` no cambian.
- Si un command propio del estudiante invoca `/config`, avísalo en el plan sin modificarlo (zona del estudiante).
- `reemplazar` `CLAUDE.md`, `README.md`, `.claude/commands/upgrade-agent.md`.
- `state/progress.json`: sin cambios de schema (sigue en v4) y sin tocar ningún dato.

---

## 4.1 — 2026-12-07

**Cambios**
- **Entorno reproducible en cualquier PC.** `entorno.json` (nuevo, en la raíz) declara la versión mínima de Python, los paquetes de pip, el kernel de Jupyter del repo y las herramientas del sistema (con `desde: fN` para las que se usan en fases futuras). `scripts/entorno.py` (nuevo, solo librería estándar, corre en un PC recién clonado) lo verifica al inicio de CADA conversación: crea `.venv` si falta o está rota, instala los paquetes del motor (jupyter, nbformat, nbclient, ipykernel, pyyaml) y los de `entorno.json` que falten o no cumplan su versión, registra el kernel en esa máquina apuntando a la `.venv`, y comprueba las herramientas. Reporta `OK` / `INSTAL` / `LUEGO` / `FALTA` y sale con 1 si algo necesita a una persona. Motivo: el repo se clona en varios PCs y las sesiones fallaban a mitad de camino por una librería instalada solo en el otro.
- `CLAUDE.md`: paso de entorno en "Al inicio de CUALQUIER conversación" (mientras haya un `FALTA` no se abre `/start-sesion` ni `/evaluacion`), sección nueva "Entorno: el repo funciona en cualquier PC" (todo Python corre con la `.venv`; cada librería o herramienta nueva se registra en `entorno.json` antes de usarla, y `/end-sesion` la commitea), los notebooks llevan en `kernelspec` el kernel del repo, y una regla nueva en "Lo que NUNCA haces".
- `/setup` corre el script en vez de pedir instalaciones a mano; `/start-sesion` y `/evaluacion` lo corren antes de empezar. `README.md`: requisitos reducidos a Git, Claude Code y Python 3.10+. `.gitignore`: `.venv/`.
- `scripts/validate_repo.py` exige `entorno.json` (schema: `python`, `kernel`, `paquetes`, `herramientas` con `nombre` y `comando`, `desde` con forma `f<n>`) y `scripts/entorno.py`. `entorno.json` pasa a la zona del estudiante; `scripts/entorno.py` es motor.

**Huellas**: existen `entorno.json` y `scripts/entorno.py`. Desde 3.0 manda el manifest: esto es solo respaldo.

**Migración desde 4.0**
- `crear` `scripts/entorno.py` (motor).
- `crear` `entorno.json` desde `entorno.template.json` con las reglas de §3.5 del protocolo: `kernel` = `tutor-<SLUG>`, `paquetes` = las librerías de pip de las fases ya recorridas hasta `posicion_actual`, `herramientas` = git más los programas del sistema que pide el roadmap, cada uno con `desde` = primera fase que lo usa. Va completo en el plan para que el estudiante lo corrija; una vez creado es zona del estudiante.
- `reemplazar` `CLAUDE.md`, `README.md`, `.gitignore` (añade `.venv/`), `.claude/commands/setup.md`, `start-sesion.md`, `evaluacion.md`, `upgrade-agent.md`.
- `state/progress.json`: sin cambios de schema (sigue en v4) y sin tocar ningún dato.
- Tras commitear el upgrade, corre `scripts/entorno.py` (`.venv/` está ignorada, no entra al commit) para dejar lista la máquina actual, y dile al estudiante que en cualquier PC donde clone el repo el tutor hará lo mismo al inicio de la conversación.

---

## 4.0 — 2026-12-07

**Cambios**
- **Evaluación por núcleo en lugar de repetición espaciada.** Los tópicos de cada fase se agrupan en núcleos de 2-4 tópicos consecutivos (`roadmap/nucleos.yaml`, nuevo). Ciclo: lecciones del núcleo → examen de 60 min + 15 de entrega en notebook → si todos los tópicos sacan ≥ 3.5 (escala 0-5) el núcleo se aprueba; si no, sesiones de refuerzo de los tópicos flojos y re-evaluación solo de esos. El núcleo siguiente queda bloqueado hasta aprobar el actual. Desaparecen los repasos al inicio de cada sesión, `next_review` y los intervalos 2/7/21 días. Motivo: los repasos sueltos de 5 minutos no daban evidencia de dominio; un examen por bloque sí, y el refuerzo se concentra donde hay hueco.
- `dominado` cambia de significado: se gana aprobando la evaluación del núcleo con ≥ 3.5 en ese tópico (o con `experto` en el diagnóstico), no superando una review. Efecto de la nota: ≥ 3.5 → `dominado`; 2.0-3.4 → sigue `aprendido`, flojo, 1 sesión de refuerzo; < 2.0 → baja a `visto`, flojo, 2 sesiones. Tras 3 intentos fallidos de un núcleo el tutor para y replantea con el estudiante; la nota de aprobación no se baja nunca.
- Rúbrica 0-5 por pregunta que califica comprensión: un error de sintaxis o de ejecución con razonamiento correcto es un 3 o un 4, y una respuesta en texto o pseudocódigo vale si demuestra la idea.
- **Protocolo /evaluacion** (nuevo command `/evaluacion`, que reemplaza a `/repaso`): el tutor arma `ejercicios/evaluaciones/<nucleo_id>/intento-<n>/examen.ipynb` (2-4 preguntas por tópico, celda de respuesta debajo de cada una), registra el reloj en `tiempos.json`, programa en segundo plano el aviso de los 60 min (tarea programada de la sesión o `sleep` en bash en segundo plano) y otro de 15 min, guarda silencio de contenido durante el examen, toma la copia `entrega.ipynb` al cerrar (por tiempo o porque el estudiante dice "terminé"), califica y deja `retroalimentacion.md` con la respuesta correcta explicada de cada pregunta. La clave no toca el disco antes de la entrega. Examen con notas de clase permitidas; web y otras IAs no.
- **Lecciones en notebook**: la lección de un tópico puede ser `leccion.ipynb` cuando se aprende ejecutando Python (matemáticas, estadística, modelos, datos), con una celda markdown (fórmulas en LaTeX) antes de cada celda de código, celdas de "predice antes de ejecutar" y una celda final "Mis notas" del estudiante; se entrega ejecutada y sin errores. Sigue siendo `leccion.md` cuando el trabajo vive en terminal o configuración. Los ejercicios de esos tópicos pueden ser `ejercicio.ipynb` con celdas `# TODO` y verificaciones `assert`; el código de producción sigue en scripts con tests.
- `state/progress.json` sube a schema v4: clave `nucleos` (`{nucleo_id: {estado, intentos, refuerzo}}`) y `nota` por tópico. `/end-sesion` es quien escribe el resultado de una evaluación y el plan de refuerzo.
- Plantillas nuevas en `ejercicios/_plantilla/`: `leccion.ipynb`, `examen.ipynb`, `retroalimentacion.md`. Carpeta nueva `ejercicios/evaluaciones/`.
- `/start-sesion` decide el tipo de sesión por el núcleo actual (lección, refuerzo, aviso de evaluación o capstone); `/end-sesion`, `/estado`, `/fase` y `/config` se adaptan; `/setup` verifica Jupyter (`nbformat`, `nbclient`); el gate de fase ya no escribe `next_review` y un tópico en `saltar` se evalúa en su núcleo como cualquier otro.
- `scripts/validate_repo.py` exige `roadmap/nucleos.yaml` (cobertura, una fase por núcleo, tópicos consecutivos, orden), la clave `nucleos` con estados y notas válidos, `/evaluacion`, las plantillas nuevas (notebooks nbformat 4), y marca como error un `.claude/commands/repaso.md` superviviente. `roadmap/nucleos.yaml` y `ejercicios/evaluaciones/**` pasan a la zona del estudiante.

**Huellas**: existe `.claude/commands/evaluacion.md` y no existe `repaso.md`; `state/progress.json` tiene `nucleos` y `version: 4`; existe `roadmap/nucleos.yaml`. Desde 3.0 manda el manifest: estas huellas son solo respaldo.

**Migración desde 3.2**
- `crear` `roadmap/nucleos.yaml`, derivado de `roadmap/roadmap.yaml` con las reglas de `references/roadmap-yaml-spec.md`. Es la única creación en zona del estudiante y va completa en el plan (núcleo, tópicos, foco) para que el estudiante la corrija antes de aprobar. El validador la reporta como aviso de archivo nuevo, no como error.
- `crear` `.claude/commands/evaluacion.md`, `ejercicios/_plantilla/leccion.ipynb`, `ejercicios/_plantilla/examen.ipynb`, `ejercicios/_plantilla/retroalimentacion.md`, `ejercicios/evaluaciones/.gitkeep`.
- `eliminar` `.claude/commands/repaso.md`. Si una personalización de `/config` tocaba `/repaso` o la repetición espaciada, es **conflicto**: el plan lo explica y el estudiante decide (lo normal es descartarla, porque el mecanismo desaparece).
- `reemplazar` `CLAUDE.md`, `README.md`, `.gitignore` (añade `.ipynb_checkpoints/`), `ejercicios/README.md`, `material/sesiones/_plantilla.md`, `.claude/commands/start-sesion.md`, `end-sesion.md`, `estado.md`, `fase.md`, `config.md`, `setup.md`, `upgrade-agent.md`.
- `state/progress.json`: `añadir clave` `nucleos: {}`; `version` (→ 4) y `_reglas` se reemplazan por los del asset. **Ningún dato del estudiante se toca**: los `next_review` existentes dentro de `topicos` se quedan como historia (el tutor los ignora) y no se añade `nota` a tópicos ya existentes (ausente equivale a `null`). Lo mismo con `repaso_proximo` en el frontmatter de las notas, si existe.
- **Sin evaluación retroactiva obligatoria**: un núcleo con todos sus tópicos en `dominado` cuenta como aprobado sin entrada en `nucleos`. Los núcleos anteriores al de `posicion_actual` que tengan tópicos solo en `aprendido` quedan "sin evaluar": no bloquean nada, `/estado` los lista y el estudiante puede presentarlos cuando quiera con `/evaluacion <nucleo_id>`. El núcleo de `posicion_actual` sigue el flujo nuevo: sus tópicos ya en `aprendido` esperan a los demás, y al completarse viene su evaluación. Dilo en el plan.
- Jupyter: el upgrade no instala software. El plan avisa que las evaluaciones necesitan `jupyter`, `nbformat`, `nbclient` e `ipykernel`, y la primera `/evaluacion` lo comprueba antes de arrancar el tiempo.

---

## 3.2 — 2026-09-24

**Cambios**
- Se eliminan los topes numéricos de líneas de los cierres en el chat (`recap de ≤8 líneas`, `Confirma en ≤4 líneas`, `resumen de ≤10 líneas`, `más de ~15 líneas`). Eran relojes de verbosidad calibrados contra modelos que se iban por las ramas; el modelo actual ajusta la longitud al contenido, y el número la estrangulaba cuando el caso pedía más. La intención se conserva como marco de audiencia ("recap breve", "el chat es donde el estudiante trabaja, no donde tú expones"), no como cifra.
- `CLAUDE.md` baja el registro en dos reglas donde el énfasis no añadía información sobre lo ya dicho (`sin excepciones`, `Esto no es opcional`), conservando el alcance real de la regla ("en todas las fases por igual"). Con el énfasis como registro por defecto los marcadores dejan de informar.
- Sin cambios de comportamiento: ninguna regla del tutor, criterio de dominio, protocolo ni invariante se toca. Es una limpieza de prompt salida de una auditoría de patrones fechados.

**Huellas**: `CLAUDE.md` dice «recap breve» y no «recap de ≤8 líneas»; no queda ningún `≤N líneas` en el archivo.

**Migración desde 3.1**
- `reemplazar` `CLAUDE.md`, `.claude/commands/end-sesion.md`, `config.md`, `upgrade-agent.md`.
- `state/progress.json`: sin cambios de schema (sigue en v3) y sin tocar ningún dato.
- No hay nada que migrar en la zona del estudiante: el cambio es de redacción del motor.

---

## 3.1 — 2026-09-24

**Cambios**
- Nuevo **gate de entrada de fase**: al entrar a una fase sin registro en `gates_fase`, la sesión se dedica a retar al estudiante tópico a tópico (10-15 min por reto, sin lección previa, tipo según el `tipo` del yaml) y a repartir cada tópico en una ruta — `saltar` (resuelto: pasa a `aprendido`/`alto` con su `next_review`), `expres` (a medias: una sesión, ejercicio primero y lección solo del hueco) o `completo` (flujo normal, donde aplica la personalización de sesiones por tópico de `state/agente.json`). El autorreporte no salta ningún reto, y ni el `criterio_dominio` de un tópico ni el capstone de la fase se relajan por la ruta asignada. Motivo: un estudiante que se subestima en el `/diagnostico` inicial quedaba con todo en `no_visto` y repetía durante semanas material que ya dominaba.
- `state/progress.json` sube a schema v3 con la clave `gates_fase`: `{fase_id: {estado, fecha, rutas, evidencia}}`, `estado` ∈ `en_curso | completado`, rutas ∈ `saltar | expres | completo`.
- `/diagnostico` exime del gate la fase donde aterriza: su cierre escribe `gates_fase.<fase de posicion_actual>` con `origen: "diagnostico"`. El gate opera desde la fase siguiente.
- `/end-sesion` es quien escribe el cierre del gate (el invariante "solo `/end-sesion` escribe `progress.json`" no cambia) y cierra el chat con la tabla `Tópico | Ruta | Por qué`.
- `/fase` muestra una columna `Ruta` y pondera la estimación por ruta (`saltar` = 0 sesiones, `expres` = 1, `completo` = ritmo real o la personalización registrada); el capstone sigue sumando 2-3 sesiones siempre. Sigue siendo solo lectura.
- `CLAUDE.md`: sección nueva "Protocolo gate de fase", disparador en la apertura de `/start-sesion`, y dos reglas nuevas en "Lo que NUNCA haces" (no saltar el capstone ni relajar criterios por una ruta; no saltar un reto por autorreporte). `/config` suma el gate a la lista de invariantes que no puede romper. `README.md`: el gate explicado en el flujo de sesión y en las reglas del juego.
- `scripts/validate_repo.py` exige la clave `gates_fase`, valida estados y rutas, y con `--fresh` la exige vacía.

**Huellas**: `state/progress.json` tiene la clave `gates_fase` y `version: 3` (y `CLAUDE.md` tiene la sección "Protocolo gate de fase"). Desde 3.0 el manifest `state/agente.json` manda: estas huellas son solo respaldo.

**Migración desde 3.0**
- `state/progress.json`: `añadir clave` `gates_fase: {}`. `version` (→ 3) y `_reglas` se reemplazan por los del asset, como hace siempre §3.5 del protocolo con esos dos campos. **Ningún dato del estudiante se toca**: ni `topicos`, ni niveles, ni `posicion_actual`, ni `pendiente`.
- `reemplazar` `CLAUDE.md`, `README.md`, `.claude/commands/start-sesion.md`, `end-sesion.md`, `diagnostico.md`, `config.md`, `fase.md`.
- **Sin gate retroactivo**: el disparador solo mira la fase de `posicion_actual`, así que las fases ya cerradas nunca generan gate. La fase en curso sí recibe su gate en la siguiente `/start-sesion`, y solo reta los tópicos que aún no están en `aprendido` o mejor — que es exactamente el caso que motiva esta versión. Dilo en el plan: la próxima sesión del estudiante será un gate y no una sesión normal.
- Si el repo ya tenía `diagnostico.estado == "completado"`, NO se escribe la exención retroactiva de la fase de aterrizaje (sería escribir datos, no schema): el gate de la fase en curso corre y la sustituye con evidencia mejor.

---

## 3.0 — 2026-09-09

**Cambios**
- Nuevo command `/upgrade-agent`: actualiza el motor del tutor a una versión nueva de la skill con plan previo, aprobación explícita y zona del estudiante intocable.
- Nuevo manifest `state/agente.json`: versión de la skill, placeholders con los que se generó el repo, personalizaciones y upgrades aplicados.
- `/config` registra cada personalización en el manifest (`personalizaciones[]`), para que los upgrades la preserven.
- Nueva carpeta `docs/upgrades/` con `_plantilla.md`: cada upgrade deja su plan y su resultado.
- `CLAUDE.md`: fila del manifest en "Archivos que gobiernan todo" y regla nueva en "Lo que NUNCA haces" (el motor solo cambia por `/config` o `/upgrade-agent`).
- `README.md`: fila de `/upgrade-agent`, estructura con `docs/upgrades/` y `state/agente.json`, sección "Actualizar el tutor".
- La skill queda versionada (`metadata.version` en `SKILL.md`) y trae `references/changelog.md`, `references/upgrade-protocol.md` y `scripts/validate_repo.py` (la validación del Paso 3 y la post-upgrade son el mismo script).

**Huellas**: existe `state/agente.json` con `skill: create-learning-agent` → la versión está en su campo `version`.

**Migración desde 2.2**
- `crear` `.claude/commands/upgrade-agent.md`, `docs/upgrades/_plantilla.md` (desde `plantilla-plan-upgrade.md`), `docs/upgrades/.gitkeep`.
- `crear` `state/agente.json` desde `agente.template.json`: `version` = la nueva, `generado_en` = fecha del primer commit del repo (`git log --reverse --format=%as | head -1`), `actualizado_en` = hoy, `placeholders` según el protocolo (recuperados del repo y confirmados en el plan), `personalizaciones` = las detectadas por diff y aprobadas, `upgrades` = la entrada de este upgrade.
- `reemplazar` `.claude/commands/config.md`, `CLAUDE.md`, `README.md`.
- `state/progress.json`: sin cambios de schema.

---

## 2.2 — 2026-08 (reconstruida)

**Cambios**
- `/break` y `/sesion` desaparecen; los sustituyen `/start-sesion` (abre y desarrolla la sesión) y `/end-sesion` (ceremonia de cierre explícita: estado, notas, commit, push). No existe pausa: `/end-sesion` se corre esté como esté la sesión.
- `state/progress.json` gana la clave `pendiente` (`null` o `{topic_id, ejercicio, paso, siguiente}`) para el trabajo a medias; `/start-sesion` lo retoma con un recap.
- Protocolos de `CLAUDE.md` y `README.md` reescritos alrededor de esos dos commands; `_reglas` de `progress.json` actualizadas.

**Huellas**: existe `.claude/commands/end-sesion.md` y no existe `state/agente.json`.

**Migración desde 2.1**
- `eliminar` `.claude/commands/break.md` y `.claude/commands/sesion.md`; `crear` `start-sesion.md` y `end-sesion.md`.
- `state/progress.json`: `añadir clave` `pendiente: null`; `reemplazar` `_reglas`.
- Si `/break` dejó contexto guardado (un archivo en `state/` distinto de `progress.json`, o una clave propia de pausa dentro de `progress.json`): conviértelo en `pendiente = {topic_id, ejercicio, paso, siguiente}` con lo que se pueda leer de él y elimina el archivo viejo. Es una excepción a "solo añadir": va explícita en el plan, con el contenido que se migra, y solo se aplica si el estudiante la aprueba.
- `reemplazar` `CLAUDE.md`, `README.md`, `.claude/commands/diagnostico.md`, `repaso.md`, `estado.md`, `fase.md`, `config.md`, `setup.md`.

---

## 2.1 — 2026-08 (reconstruida)

**Cambios**
- La teoría de cada tópico se entrega escrita en `ejercicios/fase-N/<topic_id>/leccion.md` (contenido exhaustivo + preguntas); en el chat el tutor solo pide leerla y discute las respuestas. Motivo: el chat de Claude Code no muestra bien contenido largo.
- Nueva plantilla `ejercicios/_plantilla/leccion.md`; `CLAUDE.md`, `README.md`, `ejercicios/README.md` y `/sesion` reescritos para ese flujo.

**Huellas**: existe `ejercicios/_plantilla/leccion.md` y existe `.claude/commands/break.md`.

**Migración desde 2.0**
- `crear` `ejercicios/_plantilla/leccion.md`.
- `reemplazar` `CLAUDE.md`, `README.md`, `ejercicios/README.md`, `.claude/commands/sesion.md` (efecto neto en cadena: `sesion.md` lo elimina 2.2, así que no se toca).

---

## 2.0 — 2026-08 (reconstruida)

**Cambios**
- Gate de `/setup`: el repo pide un remoto privado, prueba el push y guía el troubleshooting; sin `setup.estado == "completado"` no operan `/sesion` ni `/diagnostico`.
- 8 commands: `/setup`, `/sesion`, `/break`, `/diagnostico`, `/repaso`, `/estado`, `/fase`, `/config`.
- `state/progress.json` v2: bloques `setup` y `diagnostico` (con `nivel_global`, `niveles_por_fase`), `_reglas`.
- Código en inglés (identificadores, docstrings, comentarios); enunciados en español con paso a paso obligatorio (rutas, comandos, salida esperada).
- `material/` pasa a ser un vault de Obsidian: `.obsidian/` versionado (grafo coloreado por estado), una nota semilla por tópico en `material/fase-N/<Nombre>.md` con frontmatter espejo de `progress.json`, notas de sesión en `material/sesiones/` como hubs.
- Nuevas plantillas: `ejercicios/_plantilla/` (enunciado, starter, test), `material/sesiones/_plantilla.md`, `plantilla-nota-topico.md`; `.gitignore` con bloque del stack.

**Huellas**: existe `.claude/commands/setup.md` y no existe `ejercicios/_plantilla/leccion.md`.

**Migración desde 1.0**
- `crear` `.claude/commands/setup.md`, `fase.md`, `config.md` (`break.md` no se crea: 2.2 lo elimina).
- `state/progress.json`: `version` → `2` (schema, se reemplaza); bloque `diagnostico`: añadir `nivel_global: null`, `niveles_por_fase: {}`, `notas: []` si faltan (si `diagnostico` no existe como bloque, créalo con `estado: "pendiente"` salvo que el repo tenga tópicos con status, en cuyo caso `estado: "completado"` y `completado_en: null`); `añadir clave` `fortalezas: []`, `debilidades: []`, `sesiones_completadas` (= número de notas `material/sesiones/YYYY-MM-DD.md` si existen, si no 0), `ultima_sesion: null`; `reemplazar` `_reglas`. No se toca nada dentro de `topicos`.
- Bloque `setup` (excepción justificada: el gate bloquearía a un estudiante que ya viene usando el repo): si `git remote get-url origin` responde, `setup = {estado: "completado", remote: <url>, completado_en: <hoy>}`; si no hay remoto, `setup = {estado: "pendiente", remote: null, completado_en: null}` y el plan advierte que tras el upgrade deberá correr `/setup`.
- `crear` `material/.obsidian/app.json` y `graph.json`, `material/README.md`, `material/sesiones/_plantilla.md`, `ejercicios/_plantilla/enunciado.md`, `starter.py`, `test_starter.py`, `ejercicios/README.md`, `labs/README.md`, `.gitignore` (si ya existe: conserva al final las líneas que no estén en la plantilla).
- Semillas de tópico: por cada tópico de `roadmap/roadmap.yaml` sin nota en `material/fase-N/`, `crear` la semilla desde `plantilla-nota-topico.md` con `estado` y `nivel` leídos de `progress.json` (si el tópico ya tiene status) y los wikilinks de prerequisito según la regla del Paso 1.6 de SKILL.md. Si existe una nota del mismo tópico con otro nombre (mismo `topic_id` en frontmatter o título igual al nombre), no dupliques: añade el frontmatter que falte y déjala donde está; el plan lo lista.
- Frontmatter de notas existentes: `añadir clave` `topic_id`, `fase`, `tipo`, `estado`, `nivel`, `tags` si faltan (valores espejo de `progress.json`; `nivel: sin_evaluar` si no hay). El cuerpo no se toca.

---

## 1.0 — 2026-07 (reconstruida)

**Cambios**: primera versión del repo-tutor. `CLAUDE.md` con sesiones de ~30 min, estados `visto → aprendido → dominado`, repetición espaciada 2/7/21, diagnóstico y 4 commands: `/sesion`, `/diagnostico`, `/repaso`, `/estado`. `state/progress.json` sin bloque `setup`.

**Huellas**: no existe `.claude/commands/setup.md` (y `progress.json` no tiene bloque `setup`).

**Migración**: no aplica (versión inicial).
