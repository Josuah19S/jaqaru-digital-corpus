# scripts

Utilidades del corpus. Ejecutar **desde la raíz** del repo. Python 3.12+, sangría de 2 espacios.

## Pipeline del Vocabulario (Neli Belleza)

- `pdf_to_text.py <pdf>` — extrae el texto de un PDF a `.txt` (pypdf → pdfminer → PyMuPDF).
- `belleza_vocab_csv.py <txt> <csv>` — convierte el texto a CSV
  `id,jqr_raw,esp_raw,pos,entry_type` (detecta las secciones; no requiere `--prefijo`).
- `merge_vocab_csv.py` — unifica los CSV por fragmento con **ids globales únicos**
  → `data/processed/belleza-vocabulario-jaqaru.csv`.
- `clean_vocab_csv.py` — limpieza conservadora: añade columnas `jqr`/`esp` limpias
  (apóstrofos, siglas, guiones de OCR) manteniendo `jqr_raw`/`esp_raw` intactas.
- `normalize_vocab_csv.py` — normaliza la ortografía de `jqr` al alfabeto oficial
  (ty→tx, tr→cx, kh→k'', ph→p'', qh→q'', …); `jqr_raw` queda intacto.

## Otros

- `extract_glosary_tesoro.py` — glosario del Tesoro Jaqaru → `jqr,esp`.
- `socialmedia-downloader.py` — descarga de videos/capturas con yt-dlp.

Reglas de extracción: `../prompts/extraction-vocabulary.md`.
Detalle de hallazgos: `../docs/extraction-vocabulary-report.md`.
