# TechBot

Asistente de conocimiento técnico construido con Python e IA generativa.

Este proyecto nace como parte de mi transición al mundo de la IA.
La idea es aprender construyendo algo real y útil — no ejercicios aislados,
sino un producto que crece semana a semana a medida que domino nuevas técnicas.

---

## Por qué este proyecto

El problema que resuelve TechBot es concreto: los equipos de desarrollo acumulan
documentación técnica dispersa en Confluence, Notion, PDFs y Markdown que nadie
consulta porque es lento encontrar lo que necesitas.

TechBot convierte esa documentación en un asistente conversacional que responde
preguntas en lenguaje natural, citando únicamente lo que está en los documentos —
sin inventar, sin alucinar.

---

## Estado actual: v0.1

CLI en Python que lee archivos `.md` y `.pdf` de una carpeta local
y responde preguntas usando Claude (Anthropic) como modelo de lenguaje.

```bash
python src/techbot.py "¿Cuáles son los ciclos de vida de DI en .NET?"
```

```
Pregunta: ¿Cuáles son los ciclos de vida de DI en .NET?
Leyendo documentación...
Cargados: 1 archivo(s) — 3626 caracteres

Respuesta:
──────────────────────────────────────────────────
Según la documentación, hay tres ciclos de vida en el contenedor de DI:

1. Singleton — una sola instancia para toda la app
2. Scoped — una instancia por request HTTP
3. Transient — nueva instancia cada vez que se inyecta
──────────────────────────────────────────────────
```

### Qué cubre la v0.1
- Lectura de archivos `.md` y `.pdf` con Python y PyMuPDF
- Llamada asíncrona a la API de Anthropic con `async/await`
- System prompt para controlar el comportamiento del modelo
- Variables de entorno con `python-dotenv` — la API key nunca está en el código
- CLI funcional ejecutable desde terminal o desde PyCharm

### Lo que aún no hace
En v0.1 se manda toda la documentación al modelo en cada consulta.
Funciona bien con pocos documentos pero no escala — eso lo resuelve v0.2 con RAG.

---

## Roadmap

### v0.2 — RAG con ChromaDB *(próximo)*
En lugar de mandar toda la documentación al modelo, se trocea en chunks,
se convierten en embeddings y se almacenan en una base de datos vectorial (ChromaDB).
Cada consulta recupera solo los fragmentos más relevantes.

Esto resuelve tres problemas de v0.1: límite de tokens, coste por consulta y ruido
en el contexto.

### v0.3 — Agente con herramientas + API FastAPI
El bot deja de de ser solo un buscador y pasa a ser un agente que decide qué herramienta
usar: buscar en la BD vectorial, hacer búsqueda web, leer un fichero concreto.
Se expone como API REST con FastAPI, con streaming de respuestas via SSE.

### v1.0 — Producto completo
Frontend Angular consumiendo la API con streaming, fine-tuning del modelo
y despliegue en Azure Container Apps.

---

## Estructura del proyecto

```
techbot/
├── src/
│   ├── techbot.py      # punto de entrada CLI
│   ├── reader.py       # lector de .md y .pdf
│   └── llm.py          # llamada a Claude con contexto
├── docs/               # documentación que indexa el bot
├── notebooks/          # experimentos y evaluaciones
├── pyproject.toml      # dependencias con uv
├── .env.example        # plantilla de variables de entorno
└── .gitignore
```

---

## Instalación

```bash
# Clonar el repo
git clone https://github.com/tu-usuario/techbot.git
cd techbot

# Instalar dependencias con uv
uv sync

# Configurar la API key
cp .env.example .env
# Edita .env y añade tu ANTHROPIC_API_KEY

# Añadir documentación
# Coloca archivos .md o .pdf en la carpeta docs/

# Ejecutar
python src/techbot.py "tu pregunta aquí"
```

---

## Stack técnico

| Capa | Tecnología |
|------|-----------|
| Lenguaje | Python 3.12 |
| Gestor de paquetes | uv |
| Modelo de IA | Claude Haiku (Anthropic) |
| Lector de PDF | PyMuPDF |
| Variables de entorno | python-dotenv |
| API (v0.3) | FastAPI |
| Base de datos vectorial (v0.2) | ChromaDB |
| Frontend (v1.0) | Angular |
| Cloud (v1.0) | Azure Container Apps |

---

## Contexto de aprendizaje

Vengo de desarrollar en .NET y Angular. Este proyecto es el hilo conductor
de mi transición a IA — cada versión cubre una fase del aprendizaje:

- **v0.1** Python aplicado, async/await, integración con APIs de LLMs
- **v0.2** Embeddings, búsqueda semántica, bases de datos vectoriales, pipeline RAG
- **v0.3** Arquitecturas de agente, tool use, diseño de APIs para IA
- **v1.0** Fine-tuning, integración full stack, despliegue en cloud

El objetivo final es un producto funcional que demuestre dominio del stack completo
de IA generativa aplicada — no solo conocimiento teórico.
