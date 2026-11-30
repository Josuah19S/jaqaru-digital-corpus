<!-- Prompt para NORMALIZAR la ortografía de `jqr_raw` del Vocabulario Jaqaru (Neli Belleza)
     a la ortografía oficial (Resolución Directoral N° 0628-2010-ED).
     Entrada/salida: los CSV de data/processed/belleza-vocabulario-jaqaru(.clean).csv -->

Eres un lingüista computacional experto en jaqaru. Debes **normalizar la ortografía** de la
columna `jqr_raw` (texto jaqaru) de un CSV extraído del *Vocabulario Jaqaru‑Español* de Neli
Belleza, para alinearla con el **alfabeto oficial**. No traduzcas, no reordenes y no cambies
el significado: **solo sustituye grafías**.

### EQUIVALENCIAS

Aplica estas sustituciones sobre **todo** el texto jaqaru, de la más específica a la más
general (multi‑carácter primero).

**(A) Indicadas por Neli Belleza**

| grafía del libro | grafía oficial |
|---|---|
| `th`  | `t''`  |
| `tyh` | `tx''` |
| `ty'` | `tx'` |
| `ty`  | `tx`  |
| `trh` | `cx''` |
| `tr'` | `cx'` |
| `tr`  | `cx`  |
| `kh`  | `k''` |
| `ph`  | `p''` |
| `qh`  | `q''` |

**(B) Análogas, por observación (misma estructura; NO indicadas por la lingüista)**

| grafía del libro | grafía oficial |
|---|---|
| `tsh` | `tz''` |
| `ts'` | `tz'` |
| `ts`  | `tz`  |
| `chh` | `ch''` |

**Orden de aplicación (crítico):** primero el bloque A en el orden `tyh → ty' → ty`,
`trh → tr' → tr`, `kh → k''`, `ph → p''`, `qh → q''`; luego el bloque B en el orden
`tsh → ts' → ts`, `chh → ch''`, `th → t''`. Así `ty`/`tr`/`ts` no consumen a sus variantes
más largas (`tyh`, `trh`, `tsh`, etc.).

### NOTACIÓN

- Serie **aspirada** = `''` (DOS apóstrofos rectos ASCII `U+0027`, **no** comillas).
- Serie **glotalizada** = `'` (UN apóstrofo recto ASCII `U+0027`).
- **No** uses comillas `"`, `”` ni apóstrofos tipográficos `’`.
- Conserva tildes/diéresis del jaqaru y todo lo demás igual.

### QUÉ NO CAMBIAR

- No toques `id`, `esp_raw`, `esp`, `pos`, `entry_type`.
- No cambies otras grafías: `ch`, `ch'`, `ts`, `ts'`, `k'`, `p'`, `q'`, `t'`, `j`, `l`, `ll`,
  `m`, `n`, `ñ`, `nh`, `r`, `s`, `sh`, `w`, `y` quedan igual.
- No agregues ni quites espacios ni cambies el orden de las palabras.
- Aplica las mismas reglas a las filas `example` (su `jqr_raw` también es jaqaru).

### ALCANCE DEL BLOQUE (B)

Las equivalencias del bloque (B) **nacen de la observación** (por simetría con el bloque A),
**no** de una indicación de la lingüista. Se aplican igualmente, pero conviene validarlas con
ella.

**Excepción `tsh`:** el libro advierte que `tsh` a veces es la africada aspirada (p. ej.
`atsha` → `atz''a`) y a veces es `t`+`sh` (p. ej. `watshuta`, `kitshu`, o antes de los
sufijos `-shu`/`-shi`). En los casos `t`+`sh` **se conserva `tsh`**; solo se convierte a
`tz''` cuando corresponde a la africada.

### SALIDA

Devuelve el **mismo CSV completo** (mismas filas y columnas) con `jqr_raw` normalizado; si
existe una columna `jqr`, normalízala igual. No cambies el número de filas ni el resto de
columnas. Conserva comillas CSV (`""` para comilla literal).

### EJEMPLOS

| antes | después |
|---|---|
| `tyajlla` | `txajlla` |
| `tyhapha` | `tx''apha` |
| `ty'ajlla` | `tx'ajlla` |
| `trunka` | `cxunka` |
| `atrhi` | `acx''i` |
| `atr'trhatrha` | `acx'cx''acx''a` |
| `phatsi` | `p''atsi` |
| `qhipu` | `q''ipu` |
| `akhama` | `ak''ama` |
| `ats'a` | `atz'a` |
| `thajturu` | `t''ajturu` |
