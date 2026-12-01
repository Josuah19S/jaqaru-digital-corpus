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
| `jaqaru-vocabulary.csv` | `id,jqr,esp,pos` | 6 892 | Léxico jaqaru-español con categoría gramatical |
| `jaqaru-digital-corpus.csv` | `jqr,esp` | 2 215 | Corpus paralelo jaqaru-español (oraciones/textos) |

---

## `jaqaru-ortography.csv`

Alfabeto oficial del jaqaru: **39 grafemas** con su transcripción AFI, clase y serie.

| Columna | Descripción |
|---|---|
| `phoneme` | Grafema oficial (p. ej. `ch`, `p''`, `p'`) |
| `ipa` | Transcripción AFI entre barras (p. ej. `/t͡ʃ/`, `/pʰ/`, `/pʼ/`) |
| `type` | Clase: vocal, oclusiva, africada, fricativa, nasal, lateral, vibrante, semiconsonante |
| `serie` | sSmple / aspirada (`''`) / glotalizada (`'`) |
| `description` | Descripción articulatoria en español |

- **Reparto:** 23 `simple`, 8 `aspirada`, 8 `glotalizada`.
- **Origen:** Resolución Directoral N° 0628‑2010‑ED (normalización del alfabeto jaqaru).
- **A confirmar (lingüista):** `tx` está clasificado como *oclusiva* palatalizada `/tʲ/`
  (con `/tʲʰ/`, `/tʲʼ/`); `r` = `/ɾ/` (vibrante simple).

## `jaqaru-vocabulary.csv`

Léxico jaqaru→español con categoría gramatical.

| Columna | Descripción |
|---|---|
| `id` | identificador del lema (`<prefijo>-<nnn>`, p. ej. `a-001`) |
| `jqr` | término en jaqaru |
| `esp` | glosa en español |
| `pos` | categoría gramatical (abreviaturas abajo) |

- **Estado:** **6 892 lemas** (solo filas `lemma`; sin ejemplos ni columnas `*_raw`).
- **Origen:** extracción del *Vocabulario Jaqaru‑Español* de Neli Belleza, limpiado y
  normalizado al alfabeto oficial (`../processed/belleza-vocabulario-jaqaru.clean.csv`,
  generado con `scripts/finalize_vocab_csv.py`).
- **Categorías (`pos`):**
  - `s.` sustantivo
  - `v.` verbo
  - `v. i.` verbo intransitivo
  - `v. t.` verbo transitivo
  - `adj.` adjetivo
  - `adv.` adverbio
  - `intj.` interjección
  - `pron.` pronombre
  - `pron. rel.` pronombre relativo
  - `suf.` sufijo
  - `pref.` prefijo
  - `conj.` conjunción
  - `p. e.` palabra especial
  - `onom.` onomatopeya
  - `col.` coloquial
  - `Forma rec.` forma reconstituida.

Leyenda completa: `../processed/README.md`.

## `jaqaru-digital-corpus.csv`

Corpus **paralelo jaqaru→español** (oraciones y textos), **2 215 pares**.

| Columna | Descripción |
|---|---|
| `jqr` | segmento en jaqaru (origen) |
| `esp` | traducción en español (destino) |

- **Origen:** 713 pares de la compilación de textos, cantos/adivinanzas y material
  audiovisual (ver `../processed/audiovisual-tiktok.csv`, `songs-riddles-jaqaru.csv`, etc.)
  **+ 1 502 ejemplos** del *Vocabulario Jaqaru‑Español* de Neli Belleza (frases
  `jaqaru = glosa`, limpias y normalizadas al alfabeto oficial), añadidos con
  `scripts/finalize_corpus_csv.py`.
- **Notas:** alineación por oración. Los pares originales conservan el texto de su fuente;
  los ejemplos del vocabulario están normalizados a la ortografía oficial.