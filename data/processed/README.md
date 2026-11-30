# data/processed

Salidas generadas a partir de `../raw/` (regenerables con los scripts).

- `belleza-vocabulario-jaqaru.csv` — **corpus léxico unificado** del Vocabulario de
  Neli Belleza: `id,jqr_raw,esp_raw,pos,entry_type`, ids globales únicos (3663 lemas).
  Generado con `scripts/merge_vocab_csv.py`.
- `belleza-vocabulario-jaqaru.clean.csv` — versión limpia con
  `id,jqr_raw,jqr,esp_raw,esp,pos,entry_type`: `jqr` con limpieza + **normalización
  ortográfica** al alfabeto oficial (ty→tx, tr→cx, kh→k''…), `esp` limpio y `*_raw`
  intactos. Generado con `scripts/clean_vocab_csv.py` + `scripts/normalize_vocab_csv.py`.
- `belleza-vocabulario-jaqaru/` — por fragmento: `p<ini>-<fin>.txt` (texto) y `.csv`
  (mismo esquema, numeración local). Generado con `scripts/pdf_to_text.py` +
  `scripts/belleza_vocab_csv.py`.
- `glosary-tesoro.csv` — glosario del Tesoro Jaqaru (`jqr,esp`).
- `songs-riddles-jaqaru.csv` — cantos y adivinanzas (`jqr,esp`).
- `audiovisual-tiktok.csv` — corpus audiovisual de TikTok (`jqr,esp`).
- `tiktok/TT-*.txt` — transcripciones OCR por captura.

Esquema del vocabulario: `id,jqr_raw,esp_raw,pos,entry_type` (en filas `example`,
`pos` va vacío).