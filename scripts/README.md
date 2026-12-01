# Scripts

Utilidades del corpus. Ejecutar **desde la raíz** del repo (rutas relativas).
Python 3.12+ (`.venv/`), sangría de 2 espacios, comentarios en español.

## Detalle por script

| Script | Entrada | Salida | Qué hace |
|---|---|---|---|
| `pdf_to_text.py` | `p<ini>-<fin>.pdf` | `p<ini>-<fin>.txt` | Extrae texto plano del PDF |
| `belleza_vocab_csv.py` | `.txt` | `.csv` por fragmento | Parsea lemas/acepciones/ejemplos, detecta secciones (incluida la inicial a media sección) y asigna prefijos glotales (`CH'→chx`…) |
| `merge_vocab_csv.py` | los 10 `.csv` por fragmento | `belleza-vocabulario-jaqaru.csv` | Concatena en orden de página y renumera por sección con ids globales |
| `clean_vocab_csv.py` | corpus unificado | `…clean.csv` | Apóstrofos ASCII, siglas (`TMX-JCT`), guiones de OCR, colgantes, `*_raw` intactos |
| `normalize_vocab_csv.py` | `…clean.csv` | `…clean.csv` (in situ) | Equivalencias al alfabeto oficial sobre `jqr`; protege `tsh` = `t`+`sh` |
| `finalize_vocab_csv.py` | `…clean.csv` | `data/final/jaqaru-vocabulary.csv` | Filtra `entry_type=lemma` y deja `id,jqr,esp,pos` |
| `finalize_corpus_csv.py` | `…clean.csv` | `data/final/jaqaru-digital-corpus.csv` | Filtra `entry_type=example` y añade los pares `jqr,esp` al corpus (preserva los existentes) |

Los pasos 4–6 aceptan `--in`/`--out` para otras rutas.

## Pipeline del Vocabulario (Neli Belleza)

Orden de ejecución completo de los PDFs de `data/raw/belleza-vocabulario-jaqaru/` al dataset final:

```bash
# 1. PDF -> texto (pypdf -> pdfminer -> PyMuPDF, el primero disponible)
python scripts/pdf_to_text.py data/raw/belleza-vocabulario-jaqaru/p011-021.pdf
#    -> data/processed/belleza-vocabulario-jaqaru/p011-021.txt

# 2. Texto -> CSV por fragmento (detecta secciones; sin --prefijo)
python scripts/belleza_vocab_csv.py \
  data/processed/belleza-vocabulario-jaqaru/p011-021.txt \
  data/processed/belleza-vocabulario-jaqaru/p011-021.csv
# columnas: id,jqr_raw,esp_raw,pos,entry_type (numeración local por sección)

# 3. Unificar fragmentos con ids globales únicos
python scripts/merge_vocab_csv.py
# ruta: data/processed/belleza-vocabulario-jaqaru.csv

# 4. Limpieza conservadora (añade jqr/esp; *_raw intactos)
python scripts/clean_vocab_csv.py
# ruta: data/processed/belleza-vocabulario-jaqaru.clean.csv
# columnas: id,jqr_raw,jqr,esp_raw,esp,pos,entry_type

# 5. Normalización ortográfica de jqr al alfabeto oficial (in situ)
python scripts/normalize_vocab_csv.py
# equivalencias: ty->tx, tr->cx, kh->k'', ph->p'', qh->q'', ts->tz, ... (jqr_raw intacto)

# 6. Dataset final: solo lemas, sin columnas raw
python scripts/finalize_vocab_csv.py
# ruta: data/final/jaqaru-vocabulary.csv (id,jqr,esp,pos)

# 7. Corpus paralelo: anade los ejemplos como pares jqr,esp
python scripts/finalize_corpus_csv.py
# ruta: data/final/jaqaru-digital-corpus.csv (jqr,esp)
```

## Otros scripts

- `extract_glosary_tesoro.py` — extrae el glosario del Tesoro Jaqaru → `data/processed/glosary-tesoro.csv` (`jqr,esp`).
- `socialmedia-downloader.py` — descarga de videos/capturas con yt-dlp.

## Referencias

- Reglas de extracción: `../prompts/extraction-vocabulary.md`
- Equivalencias de normalización: `../prompts/normalization-vocabulary.md`
- Guía general del repo: `../AGENTS.md`
