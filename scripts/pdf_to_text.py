# Extrae el texto de un PDF a un .txt junto al CSV de salida.
# Uso: python scripts/pdf_to_text.py data/raw/belleza-vocabulario-jaqaru/p011-021.pdf
# Escribe: data/processed/belleza-vocabulario-jaqaru/p011-021.txt

import sys
from pathlib import Path

def extraer(ruta_pdf: Path) -> str:
  # pypdf primero; si no, pdfminer; si no, fitz (PyMuPDF).
  try:
    from pypdf import PdfReader
    return "\n".join(p.extract_text() or "" for p in PdfReader(str(ruta_pdf)).pages)
  except ImportError:
    pass
  try:
    from pdfminer.high_level import extract_text
    return extract_text(str(ruta_pdf))
  except ImportError:
    pass
  from fitz import open as abrir
  with abrir(str(ruta_pdf)) as doc:
    return "\n".join(p.get_text() for p in doc)

if __name__ == "__main__":
  pdf = Path(sys.argv[1])
  out = Path("data/processed/belleza-vocabulario-jaqaru") / (pdf.stem + ".txt")
  out.parent.mkdir(parents=True, exist_ok=True)
  out.write_text(extraer(pdf), encoding="utf-8")
  print(f"OK -> {out}")
