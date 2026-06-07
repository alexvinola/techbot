import os
from anthropic import AsyncAnthropic
from dotenv import load_dotenv

load_dotenv()

MAX_CONTEXT_CHARS = 80_000

SYSTEM_PROMPT = """Eres TechBot, un asistente técnico especializado.
Responde SOLO usando la documentación proporcionada.
Si la respuesta no está en la documentación, dilo claramente.
Sé directo, preciso y usa ejemplos de código cuando ayude."""


async def preguntar(pregunta: str, contexto_docs: str) -> str:
    client = AsyncAnthropic()

    if len(contexto_docs) > MAX_CONTEXT_CHARS:
        contexto_docs = contexto_docs[:MAX_CONTEXT_CHARS]
        contexto_docs += "\n\n[... documentación truncada ...]"

    prompt = f"""Documentación disponible:

{contexto_docs}

---

Pregunta: {pregunta}"""

    mensaje = await client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=[
            {"role": "user", "content": prompt}
        ],
    )

    return mensaje.content[0].text