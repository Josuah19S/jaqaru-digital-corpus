# AGENTS.md

Guía para agentes de IA (y personas) que trabajen en este repositorio.

## Qué es

Repositorio de tesis para compilar textos en **jaqaru** y construir un **corpus
paralelo español–jaqaru**. La fuente léxica principal es el *Vocabulario
Jaqaru‑Español* de **Neli Belleza Castro**, del que se extraen lemas y ejemplos a CSV.

## Estructura

```
data/raw/                         PDFs y capturas originales (NO se editan)
  belleza-vocabulario-jaqaru/     PDFs por fragmento (p<ini>-<fin>.pdf)
  belleza-tiktok/                 capturas de video (cuenta de Neli Belleza)
data/processed/                   salidas intermedias (regenerables)
  belleza-vocabulario-jaqaru/     .txt y .csv por fragmento
  belleza-vocabulario-jaqaru.csv  corpus unificado (ids globales únicos)
  belleza-vocabulario-jaqaru.clean.csv  limpio + normalizado (7 columnas)
  README.md                       catálogo de datasets
data/final/                       datasets finales
  jaqaru-ortography.csv           alfabeto oficial (39 grafemas)
  jaqaru-vocabulary.csv           lemas (id,jqr,esp,pos)
  jaqaru-digital-corpus.csv       corpus paralelo (jqr,esp)
scripts/                          utilidades Python (2 espacios de sangría)
prompts/                          especificaciones de extracción y normalización
docs/                             informes (excluido de git)
```

## Entorno

- Python 3.12+ (el repo se ha trabajado con 3.14). Entorno virtual en `.venv/`.
- Dependencias de extracción de PDF: `pypdf` (alternativas: `pdfminer`, `PyMuPDF`).
- Para OCR/TikTok: `easyocr`, `opencv-python-headless`, `yt-dlp`, `pillow`.
- **Ejecutar siempre desde la raíz del repositorio** (las rutas de los scripts son relativas).

## Pipeline principal — Vocabulario de Belleza

Especificación de las reglas: `prompts/extraction-vocabulary.md`.
Informe de hallazgos y decisiones: `docs/extraction-vocabulary-report.md`.

1. **PDF → texto**
   ```bash
   python scripts/pdf_to_text.py data/raw/belleza-vocabulario-jaqaru/p011-021.pdf
   # -> data/processed/belleza-vocabulario-jaqaru/p011-021.txt
   ```
2. **Texto → CSV**
   ```bash
   python scripts/belleza_vocab_csv.py \
     data/processed/belleza-vocabulario-jaqaru/p011-021.txt \
     data/processed/belleza-vocabulario-jaqaru/p011-021.csv
   # sin --prefijo: el script detecta las secciones y asigna prefijo/numeración por sección
   ```
3. **Corpus unificado** (`scripts/merge_vocab_csv.py`): concatena los CSV por fragmento en
   orden de página y renumera por sección → `data/processed/belleza-vocabulario-jaqaru.csv`.
4. **Limpieza conservadora** (`scripts/clean_vocab_csv.py`): añade columnas `jqr`/`esp`
   limpias (apóstrofos, siglas, guiones de OCR) dejando `*_raw` intactas →
   `data/processed/belleza-vocabulario-jaqaru.clean.csv`.
5. **Normalización ortográfica** (`scripts/normalize_vocab_csv.py`): aplica las
   equivalencias al alfabeto oficial sobre `jqr` (ty→tx, tr→cx, kh→k'', …), dejando
   `jqr_raw` intacto. Especificación: `prompts/normalization-vocabulary.md`.
6. **Dataset final de lemas** (`scripts/finalize_vocab_csv.py`): filtra `entry_type=lemma`
   y deja `id,jqr,esp,pos` → `data/final/jaqaru-vocabulary.csv`.
7. **Corpus paralelo** (`scripts/finalize_corpus_csv.py`): filtra `entry_type=example` y
   añade los pares `jqr,esp` al corpus existente (preserva los pares previos) →
   `data/final/jaqaru-digital-corpus.csv`.

Fragmentos: `p011-021, p022-040, p041-050, p051-062, p063-071, p072-085, p086-093,
p094-103, p104-114, p115-129`.

## Esquemas de CSV (todos UTF‑8 sin BOM, comillas dobles escapadas como `""`)

**Por fragmento y unificado:** `id,jqr_raw,esp_raw,pos,entry_type` (5 columnas).

- `id`: `<prefijo>-<nnn>` (3 dígitos) + subíndice `_a,_b…` solo si el lema tiene >1 fila.
  Prefijos glotales con `x`: `CH'→chx, TS'→tsx, TY'→tyx, TR'→trx, K'→kx, P'→px, Q'→qx, T'→tx`.
- `entry_type`: `lemma` (acepción de un lema) o `example` (frase `jaqaru = glosa`; en estas
  filas `jqr_raw` = frase, `esp_raw` = traducción, `pos` vacío).

**Limpio** (`…clean.csv`): `id,jqr_raw,jqr,esp_raw,esp,pos,entry_type` — `jqr`/`esp` son
versiones limpias y `jqr` además normalizada al alfabeto oficial (aspiradas `''`,
glotalizadas `'`); `*_raw` quedan intactos como procedencia.

**Finales:** `jaqaru-vocabulary.csv` = `id,jqr,esp,pos` (solo lemas) ·
`jaqaru-digital-corpus.csv` = `jqr,esp` (pares paralelos) ·
`jaqaru-ortography.csv` = `phoneme,ipa,type,serie,description` (alfabeto oficial,
Resolución Directoral N° 0628‑2010‑ED).

Leyenda de abreviaturas `pos` y siglas bibliográficas: `data/processed/README.md`.

## Gotchas (leer antes de tocar el pipeline)

- **Un fragmento puede abarcar varias secciones y puede EMPEZAR a media sección.** Su
  encabezado quedó en el fragmento anterior. `split_sections()` recupera ese trozo inicial
  infiriendo el prefijo por el primer lema; **no lo elimines** (es la causa de la mayor
  pérdida de datos histórica).
- La numeración de `id` **reinicia por sección en cada fragmento**; por eso los CSV por
  fragmento tienen ids repetidos entre sí. El archivo **unificado** renumera globalmente.
- **Artefactos aceptables de OCR** (no "corregir" a mano sin criterio): guiones internos
  (`sola-mente`, `exa-minar`), restos de sigla `TMX-JCT`, y prosa editorial dentro de
  artículos de sufijo (`-ma`, `-na (6)`, `-pha (3)`, `-qutru`). Están documentados en §9
  del informe.
- Ignorar/editar solo lo necesario; `.gitignore` excluye `.venv/`, `.claude/`, `docs/`, `env/`.

## Otros datasets y scripts

- `data/processed/glosary-tesoro.csv`, `songs-riddles-jaqaru.csv`, `audiovisual-tiktok.csv`
  — todos con cabecera `jqr,esp`.
- `scripts/extract_glosary_tesoro.py`, `scripts/ocr_processor.py` (OCR de capturas TikTok),
  `scripts/socialmedia-downloader.py`.

## Convenciones de código

- Python con **2 espacios** de sangría; comentarios en **español**; comentar el *por qué*,
  no el *qué*.
- Rutas relativas a la raíz del repo; no hardcodear rutas absolutas.
- No commitear secretos, `.venv/`, `.claude/` ni `docs/`.

## Verificación rápida de un CSV

```bash
python - <<'EOF'
import csv,re,collections,sys
fn='data/processed/belleza-vocabulario-jaqaru/p011-021.csv'
d=list(csv.reader(open(fn,encoding='utf-8')))[1:]
print('filas',len(d),'5col',all(len(r)==5 for r in d),
      'ids_unicos',len(set(r[0] for r in d))==len(d),
      'jqr_vacio',sum(1 for r in d if not r[1]))
print('prefijos',dict(collections.Counter(r[0].split('-')[0] for r in d)))
EOF
```

## Regenerar todo el pipeline (de los PDFs a data/final)

```bash
# por cada fragmento:
python scripts/pdf_to_text.py data/raw/belleza-vocabulario-jaqaru/p011-021.pdf
python scripts/belleza_vocab_csv.py \
  data/processed/belleza-vocabulario-jaqaru/p011-021.txt \
  data/processed/belleza-vocabulario-jaqaru/p011-021.csv
# luego, en orden:
python scripts/merge_vocab_csv.py       # unificado con ids globales
python scripts/clean_vocab_csv.py       # añade jqr/esp limpias
python scripts/normalize_vocab_csv.py   # ortografía oficial sobre jqr
python scripts/finalize_vocab_csv.py    # data/final/jaqaru-vocabulary.csv
python scripts/finalize_corpus_csv.py   # añade ejemplos a data/final/jaqaru-digital-corpus.csv
```

