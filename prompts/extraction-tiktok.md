# Extracción de pares jaqaru–español desde capturas de TikTok

Especificación para transcribir con **visión** las capturas `data/raw/belleza-tiktok/`
(cuenta de la lingüista Neli Belleza) y dejar, **por cada captura**, un archivo **CSV** con
los pares `jqr_raw`/`esp_raw` y columnas de apoyo. El consolidado
`data/processed/belleza-tiktok.csv` se arma después concatenando los CSV por captura.

> **Requiere un modelo con visión.** Si la herramienta no entrega la imagen, el proceso
> debe **abortar y reportarlo** (`NO_VISION`); nunca inventar contenido.

## Qué contiene cada imagen

- Son **fotogramas del video ya recortados** (NO capturas de la pantalla del teléfono):
  **sin UI** — no hay usuario, iconos, "Ver traducción"/"View translation", barra de estado
  ni marca de agua. Solo el material bilingüe limpio.
- Piezas del material:
  1. **Tema**: una palabra española (a veces resaltada).
  2. **Oración jaqaru**: con una palabra resaltada.
  3. **Traducción española**: de la oración (con la parte correspondiente resaltada).
  4. **Recuadros de glosa**: palabra(s) jaqaru → glosa española; la glosa puede venir como
     `palabra (verbo)` (etiqueta gramatical) o como `(caminar)` (el significado entre
     paréntesis).
  5. A veces, una **nota lingüística** (p. ej. "el sufijo -k: reafirma lo dicho").

## Variabilidad de maquetación (importante)

- Los pares palabra→glosa pueden estar **en columna (vertical)** o **en fila/columnas
  (horizontal)**.
- La oración jaqaru y su traducción pueden estar **una sobre otra** o **lado a lado**.
- Empareja cada palabra jaqaru con su glosa por **proximidad y contenido**, no solo por
  posición.

## Qué extraer (por captura)

1. `example` — par de oración completa: `jqr`/`jqr_raw` = oración jaqaru; `esp`/`esp_raw` =
   su traducción.
2. `lemma` — un par por cada palabra→glosa de los recuadros: `jqr`/`jqr_raw` = palabra
   jaqaru; `esp`/`esp_raw` = glosa española.

Orden: primero los `example` (si hay), luego los `lemma` en orden de lectura.

## Columnas

`id,jqr_raw,jqr,esp_raw,esp,pos,entry_type,notes,confidence,reviewed`

- `id` — `TT-<nnn>-<AAAAMMDD>-<i>`; `i` correlativo por captura desde 1 (orden de lectura).
- `jqr_raw` — texto jaqaru **verbatim** (conserva el caso de origen, p. ej. MAYÚSCULAS).
- `jqr` — texto jaqaru **normalizado** (ortografía + minúsculas; ver §Normalización).
- `esp_raw` — español **verbatim** (puede incluir paréntesis y mayúsculas).
- `esp` — significado/glosa en español **limpio**: minúsculas, **sin paréntesis
  envolventes**. Si la glosa viene como `(caminar)` → `esp: caminar` (el paréntesis
  encerraba el **significado**, no una etiqueta). Si el paréntesis es una **etiqueta de
  categoría** (`verbo`, `adj`, `1P`, `PL`, `progresivo`…), esa etiqueta **no** forma parte
  de `esp`: va a `pos` (si es POS válida) o a `notes`.
- `pos` — **solo para `lemma`**. Categorías (alineadas con `jaqaru-vocabulary.csv`): `s`
  sustantivo, `v` verbo, `v. i.` verbo intransitivo, `v. t.` verbo transitivo, `adj`
  adjetivo, `adv` adverbio, `intj` interjección, `pron` pronombre, `pron. rel.` pronombre
  relativo, `suf` sufijo, `pref` prefijo, `conj` conjunción, `p. e.` palabra especial,
  `onom` onomatopeya, `col.` coloquial, `Forma rec.` forma reconstituida; se admiten
  combinaciones (p. ej. `adj. y s.`, `s. y adj.`, `v. i. y v. t.`). Si la etiqueta no es
  ninguna, deja `pos` vacío y guárdala en `notes`. Para `example`: **`sentence`** (oración)
  o **`phrase`** (frase).
- `entry_type` — `lemma` (palabra→glosa) | `example` (oración→traducción).
- `notes` — nota lingüística de la imagen o de extracción ("posible lectura dudosa"); vacío
  si no hay.
- `confidence` — `high` | `medium` | `low`.
- `reviewed` — `false` por defecto.

## Uso de mayúsculas (columnas limpias `jqr` y `esp`)

- **Todo en minúsculas**, salvo:
  - **`example`** (oración/frase): **mayúscula inicial** en la primera letra.
  - **Nombres propios**: se conservan con mayúscula.
- `jqr_raw` y `esp_raw` conservan la forma **verbatim** (su caso original).

## Salida por captura — un `.csv` (con comas)

- Archivo: `data/processed/belleza-tiktok/<base>.csv`, con `base` = nombre de la imagen sin
  extensión (p. ej. `TT-025-20250302`). **Sobrescribe** cualquier salida previa de esa
  captura. (Se prescinde de `.txt`/`.json`.)
- **CSV** (comas), UTF‑8 sin BOM, RFC 4180: cabecera con las 10 columnas y una fila por par;
  entrecomilla con `"` solo si la celda contiene coma, comilla o salto de línea (comillas
  internas escapadas como `""`).

Ejemplo (formato; contenido ilustrativo):

```
id,jqr_raw,jqr,esp_raw,esp,pos,entry_type,notes,confidence,reviewed
TT-025-20250302-1,cxaka,cxaka,"hondo(a)",hondo,adj,lemma,,high,false
TT-025-20250302-2,cxana,cxana,amarrar,amarrar,v,lemma,,high,false
```

## Consolidado (fuera de esta extracción)

- `data/processed/belleza-tiktok.csv`: misma cabecera, todas las filas (lo arma el
  orquestador concatenando los `.csv` por captura).

## Normalización de `jqr` (deriva de `jqr_raw`)

1. **Aspiración con comillas dobles:** `"` (U+0022) y comillas dobles curvas (`“ ”`) dentro
   de palabra jaqaru → `''` (dos apóstrofos simples U+0027). Ej.: `MUJCHAT"` → `mujchat''`,
   `UJTQ"KI` → `ujtq''ki`. Aplica a aspiradas `t" q" k" p" ch" tx" cx" tz"`.
2. **Apóstrofos simples:** comillas curvas/agudas (´ ’ `) → `'` (U+0027).
3. **Equivalencias al alfabeto oficial** (orden de `scripts/normalize_vocab_csv.py`):
   - `tyh → tx''`, `ty' → tx'`, `ty → tx`
   - `trh → cx''`, `tr' → cx'`, `tr → cx`
   - `kh → k''`, `ph → p''`, `qh → q''`
   - `chh → ch''`, `th → t''`
   - `ts' → tz'`, `ts → tz` y `tsh → tz''` **excepto** `tsh` seguido de `u`/`i` (se deja `tsh`).
4. **Minúsculas** (con la excepción de mayúscula inicial en `example` y nombres propios).
5. No cambies nada más (conserva tildes y `ñ`).

## Criterios

- Una captura puede tener 0..n `example` y 0..n `lemma`. Si no hay contenido legible → CSV
  con solo la cabecera; nunca inventado.
- No deduzcas ni traduzcas por tu cuenta: transcribe lo que muestra la imagen.

## Verificación

- Cada `.csv`: cabecera + filas con 10 columnas; ids únicos y correlativos por captura;
  `entry_type ∈ {lemma, example}`; `confidence ∈ {high, medium, low}`; `pos` es una
  categoría válida de la lista (`s`, `v`, `v. i.`, `v. t.`, `adj`, `adv`, `intj`, `pron`,
  `pron. rel.`, `suf`, `pref`, `conj`, `p. e.`, `onom`, `col.`, `Forma rec.` o combinación)
  o vacío en `lemma`, y `sentence`/`phrase` en `example`; `jqr` = `jqr_raw` normalizado
  (incluida la regla `"`→`''` y minúsculas).
