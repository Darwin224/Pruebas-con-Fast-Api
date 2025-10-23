# servicios/pdf.py
import fitz  # PyMuPDF

async def extraer_texto_pdf(file) -> str:
    contenido = await file.read()
    doc = fitz.open(stream=contenido, filetype="pdf")
    texto = ""
    for pagina in doc:
        texto += pagina.get_text()
    return texto
