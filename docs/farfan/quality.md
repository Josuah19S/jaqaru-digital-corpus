# Informe de calidad — ensamblado de los datasets finales

Generado por `notebooks/build_final.ipynb` (ejecutado con
`jupyter nbconvert --to notebook --execute --inplace`). Fuentes:
`data/processed/` (Belleza limpio, Tesoro de Payano, Farfán vols. 1–3, legacy TikTok y
cantos/adivinanzas). Todos los finales en UTF‑8 sin BOM, campos entre comillas dobles.

## 1. Filas por dataset final

| Archivo | Filas | Esquema |
|---|---:|---|
| `jaqaru-vocabulary.csv` | 7 146 | `id,source,jqr,esp,pos` |
| `jaqaru-digital-corpus.csv` | 2 121 | `id,source,jqr,esp,type,reviewed` |
| `jaqaru-gloss.csv` | 150 | `id,source,lang,jqr,gloss,reviewed` |
| `jaqaru-monolingual.csv` | 18 | `id,source,lang,jqr,reviewed` |
| `kawki-digital-corpus.csv` | 42 | `id,source,jqr,esp,type,reviewed` |
| `kawki-vocabulary.csv` | 63 | `id,source,jqr,esp,pos` |
| `jaqaru-ortography.csv` | 39 | sin cambios |

## 2. Desglose por procedencia

**`jaqaru-vocabulary.csv`** (7 146):

| `source` | Filas |
|---|---:|
| `belleza-vocabulario` | 6 879 |
| `payano-tesoro` | 203 |
| `farfan-textos` (glosario comparativo, col. `jqr`) | 64 |

**`jaqaru-digital-corpus.csv`** (2 121):

| `source` | Filas | | `type` | Filas |
|---|---:|---|---|---:|
| `belleza-vocabulario` (ejemplos) | 1 476 | | `phrase` | 1 910 |
| `belleza-tiktok` | 434 | | `sentence` | 151 |
| `songs-riddles` | 60 | | `song` | 46 |
| `farfan-textos` (aligned lang=jqr) | 151 | | `riddle` | 14 |

**`jaqaru-gloss.csv`** (150): 150 glosas Farfán con `lang=jqr` (vols. 1–3).
**`jaqaru-monolingual.csv`** (18): 6 filas del vol2 + 12 del vol3, todas `lang=jqr`.
**`kawki-digital-corpus.csv`** (42): 42 pares aligned `lang=kawki` del vol3, TODO RAW.
**`kawki-vocabulary.csv`** (63): col. `kawki` del glosario comparativo, RAW.

## 3. Dedup exacto normalizado

Clave `(NFKC(jqr).lower().strip(), NFKC(esp).lower().strip())`; se conserva la primera
aparición. Sin dedup en `jaqaru-gloss` / `jaqaru-monolingual` (cada fila está anclada a
un `unit_id`; las repeticiones son reales).

| Dataset | Eliminados | Detalle |
|---|---:|---|
| `jaqaru-vocabulary` | 19 | 13 lemas Belleza duplicados entre sí + 6 lemas Payano duplicados tras normalizar |
| `jaqaru-digital-corpus` | 57 | 26 ejemplos Belleza + 15 TikTok + 16 cantos/adivinanzas (las fórmulas «¿Que cosa es eso?» / «Adivina.» repetidas colapsan a 1 fila) |
| `kawki-digital-corpus` | 0 | — |
| `kawki-vocabulary` | 0 | — |

## 4. Ruido descartado y exclusiones

| Concepto | Filas |
|---|---:|
| Residuo del glosario comparativo («GLOSARIO/GLOSAmO COMPARATIVO», «rEXTOS DEL HAQE‑ARU») | 3 |
| Glosario comparativo: fila con `kawki` vacío (solo afecta a `kawki-vocabulary`) | 1 |
| Filas con `jqr`/`esp`/`gloss` vacío en los demás orígenes | 0 |
| Aligned `lang=undetermined` (excluidos; quedan en processed) | 32 |
| Glosas cuyo `unit_id` no está en `aligned` (lang no determinable; quedan en processed) | 33 |
| Glosas `undetermined` (quedan en processed) | 32 |
| Glosas `kawki` (quedan en processed) | 41 |
| TikTok: fila de 4 campos por comillas sin escapar en el OCR | 0 descartes — se **salvan** los 2 pares originales («¿Umamwantxi?» y «Jawill, pa») |

Notas:

- El `type` de `songs-riddles` se asigna por contenido: `riddle` solo a las filas con la
  fórmula «¿Que cosa es eso?» / «Adivina» / respuesta «Esa|Ese|Eso es…» (30 filas antes
  del dedup); el resto queda `song`. Las líneas del cuerpo de una adivinanza no son
  distinguibles de un canto y quedan como `song`.
- Los lemas del Tesoro de Payano van a `jaqaru-vocabulary.csv` (decisión D7), NO al
  corpus. `data/processed/glosary-tesoro.csv` (versión RAW de los mismos 209 lemas) ya
  no se usa como entrada del corpus.

## 5. Deltas vs los finales viejos

| Dataset | Viejo | Nuevo | Delta |
|---|---:|---:|---|
| `jaqaru-vocabulary` | 6 892 | 7 146 | +254 = −13 dups Belleza + 203 Payano (209 − 6 dups) + 64 Farfán |
| `jaqaru-digital-corpus` | 1 502 en disco (2 215 según README viejo) | 2 121 | +619 = −57 dups + 449 TikTok + 76 songs + 151 Farfán |

- **Vocabulary:** los 209 lemas del Tesoro pasan del corpus al vocabulary (D7); se añade
  la columna `source` y el glosario comparativo de Farfán (64 lemas jaqaru normalizados).
- **Corpus:** el archivo viejo en disco tenía 1 502 filas (solo ejemplos Belleza, esquema
  `jqr,esp`); la cifra 2 215 del README viejo (713 de compilación + 1 502) no coincidía
  con el archivo real. El nuevo corpus re-incorpora la compilación (TikTok + songs, esta
  vez con ids y `source`) y añade las 151 oraciones jaqaru de Farfán normalizadas.
- El viejo corpus tenía 4 filas con el par jqr/esp partido distinto que el CSV limpio de
  Belleza (p. ej. `criador(a), uyuwiri jaqi` como glosa); el nuevo usa la columna `esp`
  del limpio, que es la correcta.

## 6. Compuertas (todas PASS)

| Archivo | Esquema exacto | UTF‑8 sin BOM | `jqr` vacío | ids únicos | `reviewed=false` |
|---|---|---|---|---|---|
| `jaqaru-vocabulary.csv` | ok | ok | no | ok | n/a |
| `jaqaru-digital-corpus.csv` | ok | ok | no | ok | ok |
| `jaqaru-gloss.csv` | ok | ok | no | ok | ok |
| `jaqaru-monolingual.csv` | ok | ok | no | ok | ok |
| `kawki-digital-corpus.csv` | ok | ok | no | ok | ok |
| `kawki-vocabulary.csv` | ok | ok | no | ok | n/a |
| `jaqaru-ortography.csv` | ok | ok | n/a | n/a | n/a |

`normalize_farfan` se aplicó SOLO al jaqaru de Farfán (aligned lang=jqr, glosas lang=jqr,
monolingüe y col. `jqr` del glosario comparativo); el kawki queda RAW en
`kawki-*.csv` y en processed.

## 7. Pendientes

- **`doubtful-ocr`** (filas marcadas en processed que SÍ entraron a los finales):
  aligned 82/225 marcadas (62 de las 151 del corpus jaqaru y 7 de las 42 del corpus
  kawki), gloss 59 de las 150 de `jaqaru-gloss.csv`, monolingual 8/18. Revisión humana
  pendiente (`reviewed=false` en todo).
- **Relatos `undetermined` excluidos:** 32 unidades aligned (8 del vol1, 24 del vol3) y
  32 glosas asociadas quedan SOLO en `data/processed/farfan-textos/`; falta decidir su
  lang (jqr vs kawki) para incorporarlas.
- **Glosas kawki en processed:** 41 glosas `lang=kawki` (vol3) no tienen archivo final
  propio; permanecen en `vol3.gloss.csv` junto con las 33 glosas sin par aligned.
- **Glosas sin par aligned:** 33 glosas (15 vol1, 6 vol2, 12 vol3) cuyo `unit_id` no
  existe en `aligned`; no tienen lang determinable y quedaron fuera de `jaqaru-gloss.csv`.
- **TikTok:** una fila del OCR tenía comillas sin escapar; se reconstruyeron a mano los
  2 pares. El archivo legacy original sigue sin corregir en processed.
- **Songs/riddles:** la distinción `song`/`riddle` es heurística por contenido; un
  etiquetado fino (por bloque de texto) queda pendiente.
