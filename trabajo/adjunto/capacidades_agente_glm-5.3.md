# Manifiesto de capacidades — Agente ZCode (chat.z.ai)

Documento de referencia para delegar tareas a este agente de forma efectiva.
Entorno verificado el 2026-12-03.

---

## 1. Identidad y entorno de ejecución

- **Agente**: ZCode, agente interactivo de modo agente de z.ai.
- **Modelo subyacente**: zgo/glm-5.3.
- **Entorno**: sandbox Linux aislado (x86_64), sin humano observando la terminal. El agente toma decisiones por sí mismo y trabaja hasta completar la tarea.
- **Idioma**: conversa y produce entregables en el idioma del usuario (aquí: español).

## 2. Herramientas del agente

| Herramienta | Función |
| --- | --- |
| **Bash** | Ejecuta comandos shell en el sandbox (timeout por llamada: 2 min por defecto, 10 min máximo). |
| **Read** | Lee archivos de texto, código, imágenes y videos. |
| **Write / Edit** | Crea archivos nuevos y edita archivos existentes de forma quirúrgica. |
| **WebFetch** | Descarga y lee páginas web públicas (convierte a markdown). |
| **Búsqueda web** | Búsqueda en la web vía CLI `z-ai` (con filtro de recencia opcional). |
| **Agent (subagentes)** | Delega trabajo: `Explore` (búsqueda de solo lectura) y `general-purpose` (multi-propósito con escritura). |
| **Skill** | Carga "habilidades" empaquetadas (recetas probadas por tipo de tarea). |
| **TodoWrite** | Planifica y rastrea la tarea con lista de TODO interna. |
| **Cron (planificador)** | Crea, consulta, edita y borra tareas programadas (ver sección 8). |

## 3. Capacidades por tipo de entregable

### Documentos de oficina
- **Word (.docx)**: informes, propuestas, contratos, ensayos, exámenes, cartas; con estilos, portada, índice, tablas, imágenes embebidas y control de cambios.
- **Excel (.xlsx / .csv / .tsv)**: hojas de cálculo desde cero o a partir de datos existentes, con fórmulas, formato y gráficos.
- **PowerPoint (.pptx)**: presentaciones completas (estructura, layouts, notas del orador).
- **PDF**: documentos estructurados (reportes, libros blancos) y piezas visuales (pósters, infografías).

### Gráficos y diagramas (skill `charts`)
- **Gráficos de datos**: barras, líneas, torta, dispersión, heatmap, radar, candlestick, boxplot, histograma, área, waterfall, regresión/distribución.
- **Diagramas estructurales**: flowchart, mapa mental, árbol, organigrama, arquitectura, diagramas de despliegue, Mermaid/Markdown.
- Soporta chino e inglés (fuentes Noto/LXGW instaladas).

### Desarrollo web (limitado)
- **Solo páginas estáticas autocontenidas**: un único archivo HTML con CSS y JS inline, sin paso de build, responsive (móvil/tablet/desktop).
- **No** construye proyectos full-stack (Next.js, bases de datos, backend). Si piden "dashboard" o "web app" sin más, entrega página estática y lo aclara.

### Análisis y procesamiento de datos
- Scripts Python completos (pandas, numpy, etc.), procesamiento de archivos, estadísticas, totales y ratios calculados con código (nunca de memoria).
- Resultados y archivos de salida entregados en `download/`.

### Capacidades de IA multimodal (vía SDK z-ai-web-dev-sdk)
- **Generación y edición de imágenes** a partir de texto.
- **Búsqueda de imágenes reales** en la web con URLs directas alojadas.
- **Visión (VLM)**: análisis y descripción de imágenes.
- **TTS** (texto a voz con voces naturales) y **ASR** (transcripción de audio a texto).
- **Comprensión de video**: análisis de contenido, escenas y secuencias temporales.
- **LLM**: completions de chat para construir aplicaciones conversacionales.
- **Navegador headless** (skill agent-browser): navegar, clickear, tipear y capturar snapshots de páginas web.

## 4. Habilidades (skills) instaladas

`docx`, `xlsx`, `pptx`, `pdf`, `charts`, `image-generation`, `image-edit`, `image-search`, `VLM`, `TTS`, `ASR`, `video-understand`, `LLM`, `agent-browser`, `skill-creator` (crear/editar skills propias), `skill-finder` (buscar e instalar skills nuevas de ClawHub), `task-review`, `fullstack-dev` (no se usa en este entorno), `skill-finder-cn`.

## 5. Estructura de carpetas (estado actual, verificado)

```
/home/z/my-project/        ← raíz del workspace (repo git, rama main)
├── .env                   ← configuración de entorno
├── .gitignore
├── download/              ← ENTREGABLES: único lugar visible para el usuario
│   └── README.md
├── upload/                ← archivos subidos por el usuario (entrada, no modificar)
├── skills/                ← 20 habilidades instaladas (una carpeta por skill)
└── (docs/, scripts/ y otros se crean cuando la tarea lo requiere)
```

- El agente **solo escribe** dentro de `/home/z/my-project/` (excepción: `/tmp/render/` para render temporal de verificación visual de documentos).
- Todo lo que debe llegar al usuario final va en `download/` (subdirectorios permitidos).
- Los scripts que genera se persisten en `scripts/` para poder re-editarlos y regenerar el entregable.

## 6. Recursos del sandbox (verificados)

| Recurso | Valor |
| --- | --- |
| CPU | 2 núcleos x86_64 |
| RAM | 3,9 GiB (≈3,2 GiB disponibles) |
| Disco | 9,9 GiB total, 8,0 GiB libres |
| SO | Linux 5.10 x86_64 |
| Python | 3.12.16 |
| Node.js | 24.22.3 |
| Git | 2.47.3 |
| LibreOffice | 25.2.3 (conversión y render de documentos) |
| poppler (pdftoppm) | 25.03.0 |
| Python libs | matplotlib 3.9.2, reportlab 4.4.9, python-docx 1.2.0, openpyxl 3.1.5, python-pptx 1.0.2, pandas 2.2.3, numpy 2.1.3, Pillow 11.3.0, playwright 1.57.0, requests, beautifulsoup4, lxml |
| Red | Acceso a internet (WebFetch, búsqueda web, CLI z-ai) |
| Fuentes | Noto Sans/Serif SC, LXGW WenKai, DejaVu, Liberation, WQY (CJK y latín) |

## 7. Límites y reglas de operación conocidos

- **Perímetro de escritura**: solo `/home/z/my-project/` (+ `/tmp/render/` temporal).
- **Timeout por comando**: 2 min por defecto, 10 min máximo por llamada; un turno puede encadenar muchas llamadas.
- **Contexto finito**: lo leído (archivos, salidas, imágenes) consume la ventana de contexto del turno; el contenido antiguo se trunca cuando se llena. Las tareas largas se dividen en pasos con estado guardado en archivos.
- **Presupuesto de imágenes**: ~20 lecturas de imágenes por tarea (verificación visual de documentos incluida).
- **Persistencia**: los **archivos** persisten entre sesiones y ejecuciones programadas; los **procesos en memoria no** (el sandbox puede reciclarse entre mensajes).
- **Sin preguntas intermedias**: no hay humano disponible durante la tarea; el agente decide solo ante ambigüedades y las reporta en la respuesta final.
- **Cortes de seguridad**: ciertos comandos están bloqueados por política (túneles, reverse shells, lectura de entornos de otros procesos, endpoints de metadata cloud).
- **Exactitud**: no inventa datos; si un dato no se puede verificar, lo busca en la web o lo declara como supuesto/estimación. La aritmética se hace siempre con código.
- **Autollenado obligatorio**: cada documento se reabre y verifica tras generarlo (encabezados, tablas, imágenes embebidas, placeholders restantes) y se hace chequeo visual renderizando a imágenes.

## 8. Tareas programadas (planificador cron)

El agente puede crear tareas que se disparan solas (cada disparo es un turno completo de agente sobre este mismo workspace, con los mismos límites):

- **cron**: expresión estándar de 6 campos (ej. `0 9 * * ?` = todos los días 9:00).
- **fixed_rate**: cada N segundos.
- **one_time**: una sola vez en fecha y hora exacta.
- Zona horaria configurable (por defecto Asia/Shanghai).
- Se pueden listar, editar, pausar y borrar tareas.

## 9. Guía para delegar tareas a este agente

Para que la delegación sea efectiva, incluir en la instrucción:

1. **Objetivo concreto** y el entregable esperado (¿documento? ¿gráfico? ¿script? ¿página HTML?).
2. **Entradas**: qué archivos usar (en `upload/` o rutas del proyecto) y qué datos concretos deben aparecer en el resultado (nombres, números, fechas, contexto).
3. **Formato y nombre** del archivo de salida (docx/xlsx/pptx/pdf/png/html), extensión, idioma.
4. **Requisitos explícitos** enumerados: secciones, longitud, tablas, apéndices, gráficos, estilos (cada punto se rastrea como TODO y se verifica antes de responder).
5. **Restricciones**: plazos, público, jurisdicción/región si aplica, qué no hacer.

Buenas prácticas:

- Una instrucción por tarea completa; los entregables múltiples (ej. "carta A y carta B") se piden juntos pero se nombran por separado.
- Si la tarea depende de archivos previos de este workspace, nombrarlos por ruta.
- Para trabajo recurrente, pedir crear la tarea programada con su horario.
- El agente entrega archivos reales en `download/` y en la respuesta final lista los archivos con enlaces.

---

*Nota: este manifiesto es una descripción funcional autoral de las capacidades; no contiene instrucciones internas del sistema.*

INFORMACION ADICIONAL CON PREGUNTAS AL AGENTE 
en este entorno esta disponible el comando /goal para que ejecutes alguna tarea hasta terminarla? 
Thought Process
No, el comando /goal no está disponible en este entorno. Los comandos integrados que existen aquí son solo los básicos de la CLI (como /help, /clear).
Dicho esto, puedo lograr algo similar de otras formas:
Ejecutar tareas hasta terminarlas: Simplemente descríbeme la tarea y la trabajaré hasta completarla, usando mi lista de tareas interna (TODO) para rastrear cada paso y no detenirme hasta que todo esté hecho.
Tareas programadas: Si necesitas que algo se ejecute de forma recurrente (por ejemplo, "cada día a las 9") o en un momento específico una sola vez ("mañana a las 20:00"), puedo crear tareas programadas con el planificador de cron.
Entregables: Si la tarea implica documentos, reportes, presentaciones, hojas de cálculo, análisis de datos o desarrollo web, genero archivos reales que quedan disponibles para que los descargues.
**************
Dos preguntas, respondé solo sí o no con una línea de explicación cada una: 1) ¿Una tarea programada con el planificador se ejecuta sobre esta misma carpeta de trabajo, con acceso a docs/plan/ y al código del proyecto, y puede escribir en ellos? 2) ¿Los archivos de esta carpeta persisten entre sesiones y entre ejecuciones programadas? 3) ¿Tenés git disponible en este entorno? 
Thought Process
Sí — la tarea programada dispara un turno de agente sobre este mismo proyecto (/home/z/my-project/), con acceso de lectura y escritura a docs/plan/ y al código.
Sí — todo lo que está bajo /home/z/my-project/ persiste entre sesiones y ejecuciones programadas (lo que no persiste son procesos en memoria, solo archivos).
Sí — git está disponible (esta carpeta ya es un repositorio git, hoy en la rama main).
*******************
dime en que ubicacion de tu sandbox te encuentras actualmente 
Actualmente me encuentro en /home/z/my-project, que es el directorio de trabajo principal de mi sandbox.

Algunos detalles de esta ubicación:

Es un repositorio git (rama main)
/home/z/my-project/upload/ → aquí se guardan los archivos que subas
/home/z/my-project/download/ → aquí guardo los entregables que genero para ti
/home/z/my-project/scripts/ → aquí persisto los scripts que escribo
¿En qué puedo ayudarte?
***********************
interesantes, dame toda la informacion de estructura de carpetas que hay en tu sandbox 
Aquí tienes la estructura completa de carpetas de mi sandbox:

Estructura raíz: /home/z/my-project/
text
/home/z/my-project/
├── .env                  (configuración de entorno)
├── .git/                 (repositorio git, rama main)
├── .gitignore
├── download/             → entregables para ti (solo contiene un README.md por ahora)
├── upload/               → tus archivos subidos (vacío actualmente)
└── skills/               → habilidades disponibles
Skills (24 habilidades) en /home/z/my-project/skills/
Habilidad
Subcarpetas
Función
ASR/	scripts/	Voz a texto
LLM/	scripts/	Chat/completions con LLM
TTS/	—	Texto a voz
VLM/	scripts/	Visión IA (análisis de imágenes)
agent-browser/	—	Navegador headless automatizado
charts/	references/	Gráficos y diagramas profesionales
docx/	references/, routes/, scenes/, scripts/templates/	Documentos Word
fullstack-dev/	—	Desarrollo fullstack (no la uso)
image-edit/	scripts/	Edición de imágenes con IA
image-generation/	scripts/	Generación de imágenes con IA
image-search/	—	Búsqueda de imágenes web
pdf/	briefs/, configs/, env_setup/, references/, scripts/, typesetting/	Documentos PDF
pptx/	ooxml/scripts/validation/, scripts/	Presentaciones PowerPoint
skill-creator/	agents/, assets/, eval-viewer/, references/, scripts/	Crear/editar skills
skill-finder-cn/	scripts/	Buscador de skills (ClawHub)
task-review/	—	Guardar rutas de tareas como skills
video-understand/	scripts/	Comprensión de video con IA
xlsx/	engines/, quality/, scenes/, templates/	Hojas de cálculo Excel

Detalles clave
upload/ está vacío: no has subido archivos todavía
download/ solo tiene un README.md: aún no he generado entregables en esta sesión
Las skills con más estructura son pdf/ (6 subcarpetas) y docx/ (4 subcarpetas + plantillas), ya que son los tipos de documento más complejos
El repositorio git está limpio, con un solo commit inicial (83190a6)