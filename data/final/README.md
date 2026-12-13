# data/final

Datasets finales del proyecto, listos para uso/entrega. Todos en **UTF‑8 sin BOM** y con
campos de texto entre comillas dobles (CSV estándar). Cada fila es un registro; en los
pares jaqaru-español las columnas `jqr`/`esp` están alineadas 1:1 por fila.

> **Notación del jaqaru:** en la ortografía oficial (Resolución Directoral N° 0628‑2010‑ED)
> la serie **aspirada** se escribe con doble apóstrofo `''` (p. ej. `p''`) y la
> **glotalizada** con apóstrofo simple `'` (p. ej. `p'`).

## Resumen

| Archivo | Columnas | Filas | Contenido |
|---|---|---:|---|
| `jaqaru-ortography.csv` | `phoneme,ipa,type,serie,description` | 39 | Alfabeto oficial (inventario fonológico) |
| `jaqaru-vocabulary.csv` | `id,source,jqr,esp,pos` | 7 535 | **Solo lemas** jaqaru-español |
| `jaqaru-digital-corpus.csv` | `id,source,jqr,esp,type,reviewed` | 2 170 | **Solo ejemplos/oraciones** (corpus paralelo) |
| `jaqaru-gloss.csv` | `id,source,lang,jqr,gloss,reviewed` | 150 | Glosas morfema a morfema de Farfán (lang=jqr) |
| `jaqaru-monolingual.csv` | `id,source,lang,jqr,reviewed` | 44 | Texto monolingüe jaqaru (Farfán + Hardman) |
| `kawki-digital-corpus.csv` | `id,source,jqr,esp,type,reviewed` | 42 | Corpus paralelo kawki-español (ortografía RAW) |
| `kawki-vocabulary.csv` | `id,source,jqr,esp,pos` | 63 | Glosario comparativo Farfán, columna kawki (RAW) |

**División de roles:** `jaqaru-vocabulary.csv` contiene SOLO lemas y
`jaqaru-digital-corpus.csv` SOLO ejemplos y oraciones; un mismo par no aparece en ambos.
Los lemas del *Tesoro de Payano* van al vocabulary (decisión D7), no al corpus.

**Hardman (2026-12-13, fase 2):** *Atqu Sawdill Palki* (32 págs. escaneadas, OCR
Tesseract `que`/`que+spa`) entra con `source=hardman-textos`: 37 pares interlineales al
corpus (`type=sentence`), 26 párrafos monolingües, y 53 lemas del glosario del cuento
(121 confiables menos 68 duplicados exactos de Belleza; 29 filas dudosas quedan en
`processed/hardman-textos/` hasta el pase humano). Curación con evidencia del
vocabulario de referencia — el *Vocabulario Jaqaru-Español* de Neli Belleza (1993),
base del proyecto (`scripts/curate_hardman.py`): `"`→`''` (aspirada), `najcx'i`
'patear', `namp'a`, `tz'iq`, `ak''ama`; 19 filas marcadas `doubtful_ocr`.

**Curación (2026-12-09):** el lado `jqr` de los datasets jaqaru no contiene las vocales
`e`/`o` del sistema de 5 vocales (RD 0628‑2010‑ED: solo i/a/u). El separador de variantes
de Belleza `" o "` se dividió en filas (`-v2`, `-v3`…), la glosa española que contaminaba
el lado jaqaru se corrigió, los numerales tiktok con columnas invertidas se
intercambiaron, y préstamos, topónimos y filas rotas se excluyeron. Detalle por fila:
`scripts/curate_final.py`; la compuerta del ensamblador verifica 0 e/o/é/ó.

Todos los datasets con columna `reviewed` llevan `reviewed=false`: pendiente de revisión
humana (ver `docs/farfan/quality.md`). El ensamblador es
`notebooks/build_final.ipynb`.

---

## `jaqaru-ortography.csv`

Alfabeto oficial del jaqaru: **39 grafemas** con su transcripción AFI, clase y serie.

| Columna | Descripción |
|---|---|
| `phoneme` | Grafema oficial (p. ej. `ch`, `p''`, `p'`) |
| `ipa` | Transcripción AFI entre barras (p. ej. `/t͡ʃ/`, `/pʰ/`, `/pʼ/`) |
| `type` | Clase: vocal, oclusiva, africada, fricativa, nasal, lateral, vibrante, semiconsonante |
| `serie` | simple / aspirada (`''`) / glotalizada (`'`) |
| `description` | Descripción articulatoria en español |

- **Reparto:** 23 `simple`, 8 `aspirada`, 8 `glotalizada`.
- **Origen:** Resolución Directoral N° 0628‑2010‑ED (normalización del alfabeto jaqaru).
- **A confirmar (lingüista):** `tx` está clasificado como *oclusiva* palatalizada `/tʲ/`
  (con `/tʲʰ/`, `/tʲʼ/`); `r` = `/ɾ/` (vibrante simple).

## `jaqaru-vocabulary.csv`

Léxico jaqaru→español con categoría gramatical. **7 535 lemas** (solo lemas; sin
ejemplos).

| Columna | Descripción |
|---|---|
| `id` | identificador del lema (`<prefijo>-<nnn>`; Belleza conserva sus ids, p. ej. `a-001`; las variantes divididas llevan sufijo `-v2`, `-v3`…; Payano `pt-###`; Farfán `fc-###`; Hardman `hpNN-gNNN`) |
| `source` | `belleza-vocabulario` \| `payano-tesoro` \| `farfan-textos` \| `hardman-textos` |
| `jqr` | término en jaqaru |
| `esp` | glosa en español |
| `pos` | categoría gramatical (abreviaturas abajo; vacío en Payano y Farfán) |

- **7 219** lemas del *Vocabulario Jaqaru‑Español* de Neli Belleza (normalizado al
  alfabeto oficial; incluye 350 variantes divididas del separador `" o "`, p. ej.
  `a-028_a`=`atxama` / `a-028_a-v2`=`atxima`; 7 filas rotas o con topónimos excluidas;
  16 duplicados exactos eliminados).
- **199** lemas del *Tesoro de la Lengua Jaqaru* (M. J. Payano; 209 en origen, 2
  excluidos por préstamo *Reniec* y 8 duplicados eliminados). Antes iban al corpus;
  decisión D7 los mueve aquí.
- **64** lemas del glosario comparativo de Farfán (col. jaqaru, normalizada con
  `scripts/farfan_normalize.py`).
- **53** lemas del glosario del cuento de Hardman (*Atqu Sawdill Palki*; 121 splits
  confiables menos 68 duplicados exactos de Belleza; `pos` vacío).
- **Categorías (`pos`):** `s.` sustantivo, `v.` verbo, `v. i.` intransitivo, `v. t.`
  transitivo, `adj.` adjetivo, `adv.` adverbio, `intj.` interjección, `pron.` pronombre,
  `pron. rel.` relativo, `suf.` sufijo, `pref.` prefijo, `conj.` conjunción, `p. e.`
  palabra especial, `onom.` onomatopeya, `col.` coloquial, `Forma rec.` reconstituida.
  Leyenda completa: `../processed/README.md`.

## `jaqaru-digital-corpus.csv`

Corpus **paralelo jaqaru→español**, **2 170 pares** (solo ejemplos y oraciones).

| Columna | Descripción |
|---|---|
| `id` | Belleza conserva sus ids (variantes divididas con sufijo `-v2`…); TikTok `tt-###`; cantos/adivinanzas `sr-###`; Farfán `unit_id` (`vN-tNN-uNNN`); Hardman `hpNN-uNNN` |
| `source` | `belleza-vocabulario` \| `belleza-tiktok` \| `songs-riddles` \| `farfan-textos` \| `hardman-textos` |
| `jqr` | segmento en jaqaru (Farfán normalizado al alfabeto oficial; Hardman curado con evidencia del vocabulario) |
| `esp` | traducción en español |
| `type` | `phrase` (ejemplos Belleza, TikTok) \| `sentence` (Farfán) \| `song` \| `riddle` |
| `reviewed` | `false` en todas las filas (pendiente de revisión) |

- **1 492** ejemplos del *Vocabulario* de Belleza (frases `jaqaru = glosa`, normalizadas;
  incluye 21 variantes divididas del separador `" o "` y la división de `r-035_o` en
  `iluru`/`kacxuru`).
- **430** pares del material audiovisual TikTok de Neli Belleza (los 11 numerales con
  columnas invertidas fueron intercambiados; `tt-223` se dividió en `tz'aka`↔`pecho` y
  `q'utxu`↔`hombro`; una fila con nombre propio excluida).
- **60** líneas de cantos y adivinanzas (el `type` song/riddle se asigna por contenido:
  fórmula «¿Que cosa es eso?» / «Adivina» → `riddle`).
- **151** oraciones de los textos de Farfán (1945‑1948), `lang=jqr`, jaqaru normalizado
  con `scripts/farfan_normalize.py`.
- **37** pares interlineales del cuento de Hardman (*Atqu Sawdill Palki*, versión
  interlineal p15–p23), curados con `scripts/curate_hardman.py`.
- Dedup exacto normalizado (clave NFKC+minúsculas); 67 duplicados eliminados.

## `jaqaru-gloss.csv`

Glosas de Farfán (glosa palabra a palabra / morfema a morfema), **solo `lang=jqr`**.

| Columna | Descripción |
|---|---|
| `id` | `unit_id` de Farfán (`vN-tNN-uNNN`) |
| `source` | `farfan-textos` |
| `lang` | `jqr` (constante) |
| `jqr` | segmento jaqaru normalizado al alfabeto oficial |
| `gloss` | glosa RAW de Farfán |
| `reviewed` | `false` |

- **150 filas.** Las glosas kawki (41), las `undetermined` (32) y las 33 sin par aligned
  quedan en `../processed/farfan-textos/vol*.gloss.csv` (ver `docs/farfan/quality.md`).

## `jaqaru-monolingual.csv`

Texto monolingüe jaqaru de Farfán (sin traducción), **solo `lang=jqr`**: **18 filas**
(6 del vol2, 12 del vol3). Columnas `id,source,lang,jqr,reviewed`; `jqr` normalizado.

## `kawki-digital-corpus.csv`

Corpus paralelo **kawki→español**: **42 oraciones** del vol3 de Farfán con
`lang=kawki`. Mismo esquema que `jaqaru-digital-corpus.csv`. El kawki queda en
**ortografía RAW de Farfán** (la normalización `farfan_normalize.py` es solo para
jaqaru).

## `kawki-vocabulary.csv`

Glosario comparativo de Farfán, **columna kawki**: **63 entradas** (RAW, `pos` vacío).
Ids `kc-###`, `source=farfan-textos`; `esp` es la glosa española del glosario
comparativo. La columna jaqaru de ese mismo glosario está en `jaqaru-vocabulary.csv`
(ids `fc-###`).

---

Notas de ensamblado, dedup, compuertas de calidad y deltas:
`docs/farfan/quality.md`.
