# AGENTS.md

Guía para agentes de IA (y personas) que trabajen en este repositorio.

## Qué es

Repositorio de tesis para compilar textos en **jaqaru** y construir un **corpus
paralelo español–jaqaru**. La fuente léxica principal es el *Vocabulario
Jaqaru‑Español* de **Neli Belleza Castro**, del que se extraen lemas y ejemplos a CSV.
Se ampliaron las fuentes: relatos de **Farfán** (1945–1948; variedades jaqaru de Tupe
y **kawki** de Cachuy, que NO se mezclan) y glosario del *Tesoro* de **Payano**.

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
data/final/                       datasets finales (ver data/final/README.md)
  jaqaru-vocabulary.csv           lemas (id,source,jqr,esp,pos) — SOLO lemas
  jaqaru-digital-corpus.csv       pares paralelos (id,source,jqr,esp,type,reviewed)
  jaqaru-gloss.csv                glosas morfológicas X.1↔X.2 de Farfán
  jaqaru-monolingual.csv          texto jaqaru sin traducción
  kawki-digital-corpus.csv        pares kawki RAW (sin normalizar)
  kawki-vocabulary.csv            lemas kawki RAW
  jaqaru-ortography.csv           alfabeto oficial (39 grafemas)
data/processed/farfan-textos/     vol{1,2,3}.{aligned,gloss,monolingual}.csv
data/processed/payano-tesoro/      glosario.csv (id,source,jqr_raw,jqr,esp,pos)
notebooks/                        notebook ensamblador (build_final.ipynb)
scripts/                          utilidades Python (2 espacios de sangría)
prompts/                          especificaciones de extracción y normalización
docs/                             informes POR AUTOR (belleza/, farfan/, hardman/, payano/) — EN git
temp/                             material de referencia/borrador — FUERA de git
```

## Entorno

- Python 3.12+ (el repo se ha trabajado con 3.14). Entorno virtual en `.venv/`.
- Dependencias de extracción de PDF: `pypdf` (alternativas: `pdfminer`, `PyMuPDF`).
- Para OCR/TikTok: `easyocr`, `opencv-python-headless`, `yt-dlp`, `pillow`.
- **Ejecutar siempre desde la raíz del repositorio** (las rutas de los scripts son relativas).

## Pipeline principal — Vocabulario de Belleza

Especificación de las reglas: `prompts/extraction-vocabulary.md`.
Informe de hallazgos y decisiones (referencia): `temp/extraction-vocabulary-report.md`.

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

## Pipeline nueva data — Farfán, Tesoro y ensamblado

Especificaciones: `prompts/normalization-farfan.md`. Informes: `docs/farfan/`, `docs/payano/`.

1. **Inventario + extracción + alineación** (`scripts/farfan_vol{1,2,3}.py`, uno por volumen):
   PDF (capa OCR, pdfminer) → post-OCR conservador → segmentación por relato
   (X.1 original · X.2 traducción literal · X.3 traducción libre) → alineación por
   unidad numerada → `data/processed/farfan-textos/vol{N}.{aligned,gloss,monolingual}.csv`
   (+ `vol3.lemas-glosario.csv`: glosarios trilingües español/jaqaru/kawki).
2. **Tesoro de Payano** (`scripts/payano_tesoro_glosario.py`): glosario →
   `data/processed/payano-tesoro/glosario.csv` (`id,source,jqr_raw,jqr,esp,pos`).
3. **Normalización Farfán** (`scripts/farfan_normalize.py`): `h`→`j`, `e`→`i`, `o`→`u`,
   `é`→`í`, `ó`→`ú`, `th`→`t''`, dígrafos aspirados — SOLO texto jaqaru (el kawki queda RAW).
4. **Ensamblado** (`notebooks/build_final.ipynb`): lee `processed/`, normaliza, filtra
   `lang=undetermined` y ruido, aplica la **curación** (`scripts/curate_final.py`,
   aprobada 2026-12-09: divide el separador de variantes de Belleza `" o "` en filas
   `-v2`, corrige la glosa española que contaminaba el lado jaqaru, intercambia los
   numerales tiktok invertidos, excluye préstamos/topónimos/filas rotas), dedup exacto
   normalizado y produce los finales con `source` y `reviewed=false`. La compuerta
   final verifica **0 vocales e/o/é/ó** en el lado `jqr` de los datasets jaqaru.

Reglas clave: `lang=undetermined` NO entra a finales; el material kawki va RAW a sus
propios CSV; `reviewed=false` hasta el pase humano con la lingüista.

## Esquemas de CSV (todos UTF‑8 sin BOM, comillas dobles escapadas como `""`)

**Por fragmento y unificado:** `id,jqr_raw,esp_raw,pos,entry_type` (5 columnas).

- `id`: `<prefijo>-<nnn>` (3 dígitos) + subíndice `_a,_b…` solo si el lema tiene >1 fila.
  Prefijos glotales con `x`: `CH'→chx, TS'→tsx, TY'→tyx, TR'→trx, K'→kx, P'→px, Q'→qx, T'→tx`.
- `entry_type`: `lemma` (acepción de un lema) o `example` (frase `jaqaru = glosa`; en estas
  filas `jqr_raw` = frase, `esp_raw` = traducción, `pos` vacío).

**Limpio** (`…clean.csv`): `id,jqr_raw,jqr,esp_raw,esp,pos,entry_type` — `jqr`/`esp` son
versiones limpias y `jqr` además normalizada al alfabeto oficial (aspiradas `''`,
glotalizadas `'`); `*_raw` quedan intactos como procedencia.

**Finales** (detalle en `data/final/README.md`): `jaqaru-vocabulary.csv` =
`id,source,jqr,esp,pos` (solo lemas: Belleza + Tesoro + glosario Farfán) ·
`jaqaru-digital-corpus.csv` = `id,source,jqr,esp,type,reviewed` (solo ejemplos) ·
`jaqaru-gloss.csv` = glosas morfológicas X.1↔X.2 · `jaqaru-monolingual.csv` = texto
jaqaru sin par · `kawki-digital-corpus.csv` y `kawki-vocabulary.csv` = material kawki
RAW · `jaqaru-ortography.csv` = `phoneme,ipa,type,serie,description` (alfabeto oficial,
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
- Ignorar/editar solo lo necesario; `.gitignore` excluye `.venv/`, `.claude/`, `temp/`.
  `docs/` SÍ se commitea (informes por autor).

## Otros datasets y scripts

- `data/processed/songs-riddles-jaqaru.csv`, `audiovisual-tiktok.csv` — cabecera `jqr,esp`;
  entran al corpus vía el notebook (source=songs-riddles / belleza-tiktok).
  `glosary-tesoro.csv` quedó superseded por `payano-tesoro/glosario.csv` (los lemas del
  Tesoro van a vocabulary, no al corpus).
- `scripts/extract_glosary_tesoro.py` (superseded), `scripts/ocr_processor.py` (OCR de
  capturas TikTok), `scripts/socialmedia-downloader.py`, `scripts/farfan_vol{1,2,3}.py`,
  `scripts/payano_tesoro_glosario.py`, `scripts/farfan_normalize.py`,
  `scripts/curate_final.py` (curación de finales aplicada por el ensamblador).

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

