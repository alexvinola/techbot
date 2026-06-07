import asyncio
import sys
from pathlib import Path

from reader import leer_documentacion
from llm import preguntar


async def main() -> None:
    if len(sys.argv) < 2:
        print("Uso: python src/techbot.py \"tu pregunta aquí\"")
        sys.exit(1)

    pregunta = " ".join(sys.argv[1:])
    docs_dir = Path(__file__).parent.parent / "docs"

    print(f"\nPregunta: {pregunta}")
    print("Leyendo documentación...\n")

    contenido = leer_documentacion(docs_dir)

    if not contenido:
        print("No hay documentación en /docs. Añade archivos .md o .pdf.")
        sys.exit(1)

    print(f"Cargados: {contenido['total_archivos']} archivo(s) — {contenido['total_chars']} caracteres\n")
    print("─" * 50)

    respuesta = await preguntar(pregunta, contenido["texto"])

    print("\nRespuesta:")
    print("─" * 50)
    print(respuesta)
    print("─" * 50)


if __name__ == "__main__":
    asyncio.run(main())