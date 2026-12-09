# data/processed

Salidas generadas a partir de `../raw/` con los scripts de `scripts/` (regenerables;
no editar a mano). Todas en UTF‑8 sin BOM.

## Vocabulario Jaqaru‑Español (Neli Belleza)

Fuente: `../raw/belleza-vocabulario-jaqaru/p<ini>-<fin>.pdf` (10 fragmentos, p011–p129).
Pipeline: `pdf_to_text.py` → `belleza_vocab_csv.py` → `merge_vocab_csv.py` →
`clean_vocab_csv.py` → `normalize_vocab_csv.py`. Reglas de extracción:
`../prompts/extraction-vocabulary.md`; normalización: `../prompts/normalization-vocabulary.md`.

### Archivos

| Archivo | Columnas | Contenido |
|---|---|---|
| `belleza-vocabulario-jaqaru.csv` | `id,jqr_raw,esp_raw,pos,entry_type` | Corpus unificado (ids globales únicos; 8 394 filas, 3 663 lemas) |
| `belleza-vocabulario-jaqaru.clean.csv` | `id,jqr_raw,jqr,esp_raw,esp,pos,entry_type` | Limpieza + normalización ortográfica en `jqr`/`esp`; `*_raw` intactos |
| `belleza-vocabulario-jaqaru/` | — | Por fragmento: `p<ini>-<fin>.txt` (texto del PDF) y `.csv` (numeración local por sección) |

### Columnas

- `id` — `<prefijo>-<nnn>` (+ subíndice `_a,_b…` si el lema tiene varias filas).
  Prefijo = sección del diccionario; glotales con `x` (`CH'→chx`, `TS'→tsx`, `TY'→tyx`,
  `TR'→trx`, `K'→kx`, `P'→px`, `Q'→qx`, `T'→tx`).
- `jqr_raw` / `esp_raw` — texto tal como sale del PDF (procedencia; conserva ortografía del
  libro y artefactos de OCR).
- `jqr` / `esp` — versión limpia; `jqr` además **normalizada al alfabeto oficial**
  (ty→tx, tr→cx, kh→k'', ph→p'', qh→q'', ts→tz…; aspiradas `''`, glotalizadas `'`).
- `pos` — categoría gramatical (ver abreviaturas).
- `entry_type` — `lemma` (acepción) o `example` (frase ilustrativa `jaqaru = glosa`;
  en estas filas `pos` va vacío).

### Abreviaturas de `pos` (formas del libro → valor en el CSV)

| Libro | CSV | Significado |
|---|---|---|
| `s.` | `s` | sustantivo |
| `v.` | `v` | verbo |
| `v. i.` | `v. i.` | verbo intransitivo (no admite objeto directo) |
| `v. t.` | `v. t.` | verbo transitivo (admite objeto directo) |
| `adj.` | `adj` | adjetivo |
| `adv.` | `adv` | adverbio |
| `intj.` | `intj` | interjección |
| `pron.` | `pron` | pronombre |
| `pron. rel.` | `pron. rel.` | pronombre relativo |
| `suf.` | `suf` | sufijo |
| `pref.` | `pref` | prefijo |
| `conj.` | `conj` | conjunción |
| `p. e.` | `p. e.` | palabra especial (no es adjetivo, sustantivo ni verbo, ni pertenece a clases bien determinadas de palabras) |
| `onom.` | `onom` | onomatopeya |
| `col.` | — | lenguaje coloquial, informal o familiar |

Las categorías compuestas se conservan juntas: `adj. y s.`, `s. y adj.`, `v. i. y v. t.`.

### Otras marcas del libro (aparecen en `esp_raw`; se limpian en `esp`)

- **Siglas bibliográficas** (se eliminan en `esp`): `II` Isidoro Iturrizaga, *Monografía de
  Tupe* (Ensayos Geográficos t. III, Lima, PUC, 1941, p. 77‑121) · `JMBF` José M. B. Farfán,
  *Diccionario Conciso Castellano‑Haqearu‑Quechua* (Rev. Museo Nacional t. XXX, Lima, 1961,
  p. 19‑40) · `SB` José Sebastián Barranca, *Fragmentos de una Gramática para el Cauqui*
  (El Siglo, Lima, 1876; reproducido por José Matos Mar, *Yauyos, Tupe y el Idioma kauke*,
  Rev. Museo Nacional t. XXV, Lima, 1956, p. 140‑183) · `TMX-JCT` Toribio Mejía Xesspe y
  Julio César Tello, *Paracas II Parte*, Lima, 1979, UNMSM, p. 7‑29.
- **`u. a.`** — uso antiguo (palabra, acepción o giro idiomático caído en desuso y que solo
  recuerdan personas mayores).
- **`Forma rec.`** — forma reconstituida (posible pronunciación original de la palabra,
  deducida comparándola con voces del quechua y del aimara altiplánico).
- **`V.`** — véase (remisión; las entradas que son solo remisión se descartan).

## Capturas de TikTok (belleza-tiktok)

Fuente: `../raw/belleza-tiktok/TT-<nnn>-<AAAAMMDD>.png` (52 capturas de la cuenta de la lingüista Neli Belleza). Extracción con visión según `../prompts/extraction-tiktok.md`.

| Archivo | Columnas | Contenido |
|---|---|---|
| `belleza-tiktok.csv` | `id,jqr_raw,jqr,esp_raw,esp,pos,entry_type,notes,confidence,reviewed` | Consolidado de las 52 capturas (429 filas: 156 `example` + 273 `lemma`) |
| `belleza-tiktok/TT-<nnn>-<AAAAMMDD>.csv` | ídem | Un CSV por captura |

- `jqr_raw` / `esp_raw` — verbatim (procedencia). `jqr` — normalizado al alfabeto oficial. `esp` — limpio y en minúsculas.
- `entry_type` — `lemma` (palabra→glosa) o `example` (oración→traducción); en `example`, `pos` = `sentence`/`phrase`.
- `pos` (solo `lemma`) usa las mismas abreviaturas del vocabulario (s, v, v. i., v. t., adj, adv, intj, pron, pron. rel., suf, pref, conj, p. e., onom, col.).
- `confidence` (`high`/`medium`/`low`) y `reviewed` (revisión humana pendiente).

## Farfán — Textos del Haqe-aru o Kawki (farfan-textos)

Fuente: `../raw/farfan-textos-haqe-aru-kawki-{1,2,3}.pdf` (1945–1948; relatos de Tupe=jaqaru
y Cachuy=kawki). Pipeline: `scripts/farfan_vol{1,2,3}.py` (post-OCR + segmentación por
relato X.1 original / X.2 traducción literal / X.3 traducción libre + alineación por
unidad numerada). Informes: `docs/farfan/`.

| Archivo | Columnas | Contenido |
|---|---|---|
| `farfan-textos/vol{N}.txt` | — | Texto crudo del PDF (capa OCR) |
| `farfan-textos/vol{N}.aligned.csv` | `unit_id,relato,lang,type,jqr_raw,esp_raw,notes` | Pares X.1↔X.3 (`lang`: jqr/kawki/undetermined) |
| `farfan-textos/vol{N}.gloss.csv` | `unit_id,jqr_raw,gloss_raw,notes` | Glosas X.1↔X.2 |
| `farfan-textos/vol{N}.monolingual.csv` | `unit_id,relato,lang,jqr_raw,notes` | Unidades sin par |
| `farfan-textos/vol3.lemas-glosario.csv` | `esp,jqr,kawki` | Glosarios comparativos trilingües (~64 entradas) |
| `farfan-textos/vol{N}.footnotes.txt` | — | Notas al pie apartadas por el post-OCR |

- `unit_id` = `vN-tNN-uNNN` (volumen-relato-unidad); `notes` = `doubtful-ocr` cuando aplica.
- `lang=undetermined` NO pasa a finales (relatos t2 y t3 del vol. 1, t15 del vol. 3).

## Payano — Tesoro de nombres jaqaru (payano-tesoro)

Fuente: `../raw/payano-tesoro-nombres-jaqaru/glosario.pdf`. Pipeline:
`scripts/payano_tesoro_glosario.py`. Informe: `docs/payano/extraction.md`.

| Archivo | Columnas | Contenido |
|---|---|---|
| `payano-tesoro/glosario.csv` | `id,source,jqr_raw,jqr,esp,pos` | 209 lemas (`pt-###`); ortografía ya oficial (solo `"`→`''`); `pos` vacío (la fuente no indica categoría) |

## Otros datasets

- `glosary-tesoro.csv` — **superseded** por `payano-tesoro/glosario.csv` (los lemas del
  Tesoro van al vocabulary, no al corpus).
- `songs-riddles-jaqaru.csv` — cantos y adivinanzas (`jqr,esp`).
- `audiovisual-tiktok.csv` — corpus construido a partir de audiovisuales de TikTok (`jqr,esp`).
