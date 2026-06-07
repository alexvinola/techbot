from pathlib import Path


def leer_markdown(ruta: Path) -> str:
    return ruta.read_text(encoding="utf-8")


def leer_pdf(ruta: Path) -> str:
    try:
        import fitz
    except ImportError:
        return "[PDF no procesado: instala pymupdf]\n"

    texto = ""
    with fitz.open(ruta) as doc:
        for pagina in doc:
            texto += pagina.get_text()
    return texto


def leer_documentacion(carpeta: Path) -> dict | None:
    if not carpeta.exists():
        return None

    todos = sorted(carpeta.glob("**/*.md")) + sorted(carpeta.glob("**/*.pdf"))

    if not todos:
        return None

    partes: list[str] = []
    for ruta in todos:
        partes.append(f"\n\n--- Archivo: {ruta.name} ---\n")
        if ruta.suffix == ".md":
            partes.append(leer_markdown(ruta))
        elif ruta.suffix == ".pdf":
            partes.append(leer_pdf(ruta))

    texto = "\n".join(partes)
    return {
        "texto": texto,
        "total_archivos": len(todos),
        "total_chars": len(texto),
        "archivos": [r.name for r in todos],
    }