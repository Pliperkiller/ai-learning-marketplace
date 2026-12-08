# Tutor {{TEMA}} — con Claude Code

Repo-tutor personal: Claude Code actúa como tutor de {{TEMA}} siguiendo el roadmap de `docs/roadmap.md`, con sesiones de ~30 minutos en las que **siempre se produce trabajo verificable**. Todo el estado vive en el repo, así que puedes continuar desde cualquier PC con acceso a él.

## Requisitos

- Git y un repo privado (GitHub/GitLab)
- Claude Code — funciona en la terminal y en VS Code: https://docs.claude.com/en/docs/claude-code/overview
- Python 3.10 o más reciente. Todo lo demás de Python (Jupyter incluido) lo instala el tutor en la `.venv` del repo con `scripts/entorno.py`
- {{REQUISITOS_EXTRA}}

## Instalación (una sola vez)

```bash
unzip tutor-{{SLUG}}.zip && cd tutor-{{SLUG}}
claude
> /setup
```

`/setup` inicializa git, te pide crear un repo privado vacío (GitHub/GitLab) y pegarle la URL, hace el primer push y te guía con el troubleshooting si algo falla. Hasta que `/setup` no termine bien, el tutor no ejecuta `/diagnostico` ni `/start-sesion`.

## Primera vez

```bash
> /diagnostico
```

El tutor te ubica en el roadmap con preguntas puntuales sobre cada tópico (nada de "¿sabes mucho o poco?") y ejercicios reales, y te asigna un nivel por fase: nulo, bajo, medio, alto o experto. Puede tomar 1-3 sesiones; el avance queda guardado. Al terminar, `state/progress.json` refleja tu punto de partida real.

## Flujo de cada sesión

```bash
git pull      # traes el estado más reciente
claude
> /start-sesion
> ... (30 min de trabajo)
> /end-sesion
```

Al correr `/end-sesion`, el tutor actualiza el estado, escribe apuntes y bitácora, y hace **commit + push** por ti. En otro PC: clonar, `git pull`, `/start-sesion`, y sigues exactamente donde ibas.

Al inicio de cada conversación el tutor corre `scripts/entorno.py`: crea la `.venv` si no existe, instala lo que falte de `entorno.json`, registra el kernel de Jupyter y verifica las herramientas del sistema (git, Docker...). Lo que no se puede instalar solo (un programa del sistema) te lo explica y no arranca la sesión hasta que esté. Cada librería nueva que introduce una lección queda en `entorno.json`, así que el otro PC la instala sola la próxima vez.

### Núcleos y evaluaciones

Los tópicos de cada fase están agrupados en **núcleos** de 2-4 tópicos (`roadmap/nucleos.yaml`). Recibes las lecciones del núcleo y, cuando todos sus tópicos están aprendidos, presentas una **evaluación**:

```
lecciones del núcleo → /evaluacion (60 min + 15 para entregar)
   ├─ todos los tópicos ≥ 3.5 → núcleo aprobado → siguiente núcleo
   └─ algún tópico < 3.5 → sesiones de refuerzo → re-evaluación solo de esos tópicos
```

- El examen es un notebook que arma el tutor: respondes en la celda que hay debajo de cada pregunta, en código, texto o pseudocódigo. Puedes consultar tus notas de clase; la web y otras IAs no.
- El tutor programa un aviso a la hora; desde ahí tienes 15 minutos para revisar y guardar (Ctrl+S). Si terminas antes, dile "terminé".
- Cada pregunta se califica de 0 a 5 y cuenta la comprensión, no solo la respuesta exacta. Un tópico se aprueba con **3.5**; el núcleo, cuando todos sus tópicos aprueban. La retroalimentación queda en `ejercicios/evaluaciones/<núcleo>/intento-<n>/retroalimentacion.md`.
- No hay repasos al inicio de cada sesión, y no se abre el núcleo siguiente hasta aprobar el actual.

### Gate de fase

La primera sesión de cada fase nueva es distinta: es el **gate de entrada**. En vez de enseñarte, el tutor te pone un reto corto por tópico (10-15 min, sin lección previa) y decide con tu respuesta cuánta enseñanza necesitas: `saltar` lo que ya resuelves, `expres` una sola sesión donde falte una pieza, `completo` el flujo normal. Decir "esto ya lo sé" no salta el reto — la ruta se gana resolviendo, no declarando. Lo que el gate NO toca: los criterios de dominio y el capstone de la fase siguen siendo exactamente los mismos.

## Comandos

| Comando | Qué hace |
|---|---|
| `/setup` | Configuración inicial: conectar el repo de progreso (una sola vez) |
| `/diagnostico` | Sesión 0: ubicarte en el roadmap |
| `/start-sesion` | Abre una sesión de estudio de ~30 min (`/start-sesion <topic_id>` fuerza un tópico); si quedó trabajo a medias, lo retoma con recap |
| `/end-sesion` | Cierra la sesión ahora mismo: estado, apuntes, bitácora, commit y push. Úsalo siempre al terminar, aunque el ejercicio quede a medias |
| `/evaluacion` | Examen del núcleo actual: notebook de 1 h + 15 min para entregar, calificado de 0 a 5 (`/evaluacion <núcleo>` para uno anterior sin evaluar). Se cierra con `/end-sesion` |
| `/estado` | Resumen de progreso, solo lectura |
| `/fase` | Estado de una fase (con la ruta que el gate asignó a cada tópico) + fecha tentativa de cierre según tu ritmo |
| `/config-learning-agent` | Ajustar el tutor (commands, roadmap, reglas) y publicar el cambio |
| `/upgrade-agent <ruta>` | Actualizar el motor del tutor a una versión nueva de la skill: primero un plan en `docs/upgrades/`, aplica solo con tu `aprobado` |

## Estructura

```
tutor-{{SLUG}}/
├── CLAUDE.md              # instrucciones del tutor (se cargan solas)
├── entorno.json           # lo que el repo necesita en cualquier PC (paquetes, kernel, herramientas)
├── scripts/entorno.py     # lo verifica e instala en .venv (la .venv no se versiona)
├── roadmap/
│   ├── roadmap.yaml       # currículo estructurado ({{N_TOPICOS}} tópicos, {{N_FASES}} fases)
│   └── nucleos.yaml       # tópicos agrupados en núcleos de evaluación
├── docs/
│   ├── roadmap.md         # versión humana del roadmap, con fuentes
│   └── upgrades/          # historial de actualizaciones del tutor (un plan por upgrade)
├── state/
│   ├── progress.json      # fuente de verdad de tu avance (lo escribe el tutor)
│   └── agente.json        # versión de la skill, placeholders y personalizaciones (motor)
├── material/              # vault de Obsidian: notas por tópico + notas de sesión
│   ├── .obsidian/         # config del vault (grafo coloreado por estado), versionada
│   ├── fase-N/            # una nota por tópico, con wikilinks y frontmatter
│   └── sesiones/          # una nota-bitácora por sesión (hubs del grafo)
├── ejercicios/            # lecciones (notebooks), enunciados, esqueletos, tests y tus soluciones
│   ├── evaluaciones/      # un examen por núcleo e intento, con tu entrega y la retroalimentación
│   └── _plantilla/        # formato estándar de lección, ejercicio y examen
└── labs/                  # infraestructura local para ejercicios (si aplica)
```

## Visualizar en Obsidian

Abre `material/` como vault ("Open folder as vault"). La vista de grafo muestra
los tópicos coloreados por estado (gris = no visto, ámbar = visto, verde-azulado =
aprendido, morado = dominado) y las sesiones en coral conectando lo que se usó
junto — la config ya viene en `material/.obsidian/` y se comparte entre tus PCs
vía git (solo el estado de ventanas queda fuera). Las mismas notas se leen como
markdown plano desde VS Code.

## Actualizar el tutor

La skill `create-learning-agent` evoluciona (nuevos commands, mejores protocolos de sesión, explicación, evaluación). Este repo no se actualiza solo; lo haces con `/upgrade-agent`:

```bash
# 1. Descarga la versión nueva de la skill desde claude.ai (archivo .skill) y déjala donde el tutor la vea, p. ej. ~/Downloads
claude
# 2. (recomendado) entra en plan mode con Shift+Tab: el tutor solo analiza hasta que apruebes
> /upgrade-agent ~/Downloads
# 3. Lee el plan en docs/upgrades/<fecha>-v<actual>-a-v<nueva>.md y responde "aprobado" (o pide cambios)
```

Se actualiza el **motor** (commands, `CLAUDE.md`, plantillas, comportamientos) conservando tus ajustes de `/config-learning-agent`. No se tocan el roadmap, tu progreso, tus notas ni tus ejercicios. Cada upgrade queda como commit + tag `agente-v<versión>`, así que se revierte con `git revert`.

## Reglas del juego (resumen)

- **Aquí se produce**: cada tópico exige trabajo tuyo; el tutor lo ejecuta o revisa — no acepta "ya lo hice".
- La teoría no llega por el chat: cada tópico nuevo trae su lección (contenido + preguntas), en un notebook `leccion.ipynb`. La lees y ejecutas celda a celda en tu editor (también los comandos de terminal, desde celdas `!`) y respondes las preguntas en el chat.
- Al entrar a una fase nueva el tutor te reta antes de enseñarte: lo que resuelvas se salta, lo que falles se enseña completo. El capstone de la fase no se salta nunca.
- `dominado` solo se gana aprobando la evaluación del núcleo con **3.5 o más** en ese tópico.
- `state/progress.json` lo escribe únicamente el tutor, en `/end-sesion`.
- Si pides la solución completa, el tópico no avanza esa sesión: te espera una variante del ejercicio.
