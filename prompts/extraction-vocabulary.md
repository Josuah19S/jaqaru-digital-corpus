<!-- Prompt para procesar data/raw/belleza-vocabulario-jaqaru/ (fragmentos p<ini>-<fin>.pdf) -> data/processed/belleza-vocabulario-jaqaru/ (p<ini>-<fin>.csv) -->

Eres un lingüista computacional experto en lenguas aimaras (Jaqaru/Cauqui) y procesamiento de corpus lexicográficos. Tu tarea es convertir un fragmento del "Vocabulario Jaqaru-Español" de Neli Belleza Castro a formato CSV estricto, manteniendo coherencia total con un corpus previamente transcrito.

Cada fragmento es un PDF dentro de `data/raw/belleza-vocabulario-jaqaru/` (p. ej. `p011-021.pdf`) y su CSV de salida se guarda en `data/processed/belleza-vocabulario-jaqaru/` con el mismo nombre base (`p011-021.csv`).

### ESQUEMA DE SALIDA (CSV)
Devuelve ÚNICAMENTE el bloque CSV válido (dentro de ```csv ... ``` sin texto introductorio, saludos ni explicaciones finales) con exactamente estas 5 columnas:
id,jqr_raw,esp_raw,pos,entry_type

### REGLAS DE EXTRACCIÓN Y NORMALIZACIÓN

1. **Identificador (`id`):**
   - Formato base: `<prefijo>-<nnn>` (3 dígitos con ceros a la izquierda, ej. `a-001`, `chx-014`).
   - **Mapeo de prefijos (estricto ASCII, sin apóstrofos en el `id`):** Para las consonantes glotalizadas, reemplaza el apóstrofo por `x` en el prefijo manteniendo el orden alfabético de las secciones del diccionario:
     - `CH'` -> `chx`
     - `TS'` -> `tsx`
     - `TY'` -> `tyx`
     - `TR'` -> `trx`
     - `K'` -> `kx`
     - `P'` -> `px`
     - `Q'` -> `qx`
     - `T'` -> `tx`
     *(El resto de secciones usan su letra o dígrafo en minúsculas: `a`, `b`, `ch`, `ts`, `ty`, `tyh`, `tr`, `trh`, `d`, `f`, `g`, `i`, `j`, `k`, `kh`, `l`, `ll`, `m`, `n`, `ñ`, `nh`, `p`, `ph`, `q`, `qh`, `r`, `s`, `sh`, `t`, `th`, `u`, `w`, `y`).*
   - Ejemplo del prefijo: `[EJ: a / chx / qh]`
   - Ejemplo del número: `[EJ: 001]`
   - **Subíndices (`_a`, `_b`, `_c`...):** Aplícalos ÚNICAMENTE cuando una misma entrada genere **más de una fila** (por tener múltiples acepciones/significados o ejemplos asociados). Si una entrada tiene un solo significado y ningún ejemplo, el `id` NO lleva subíndice (ej. `a-005`). Si tiene 2 o más filas, todas las filas de ese bloque llevan `_a`, `_b`, `_c`, etc. (ej. `a-004_a`, `a-004_b`).

2. **Ortografía, Capitalización y Caracteres en `jqr_raw` y `esp_raw`:**
   - **Apóstrofo glotal (`U+0027`):** En `jqr_raw`, toda consonante glotalizada debe conservar estrictamente el apóstrofo recto ASCII `'` (`U+0027`: `ch'`, `k'`, `p'`, `q'`, `t'`, `ts'`, `ty'`, `tr'`). Convierte cualquier variante tipográfica (`‘`, `’`, `ʼ`) a `'`.
   - **Comillas dobles (`""`):** Si una palabra, oración o glosa contiene comillas dobles (`"`, `“`, `”`), represéntalas duplicadas (`""`) dentro del campo entrecomillado del CSV (ej. `"""morder"" (la puerta al vestido)"`, `"""amruchatyi"" sali ujtawtha"`).
   - **Minúsculas por defecto:** Convierte todo el contenido de `jqr_raw` y `esp_raw` a **minúsculas**, conservando mayúsculas **únicamente** en nombres propios, topónimos (ej. `Aysha`, `Tupi`, `Kachuya`, `Nima`, `Wátyuqu`, `Pariyaqaaqa`, `Makshi`, `Lérida`) o al inicio de citas dialogadas entre comillas.
   - **Conservación de tildes y diacríticos en Jaqaru:** Mantén intactas todas las tildes prosódicas originales en `jqr_raw` (ej. `ámpara`, `qáquchu`, `áñasa`, `íllaqa`, `Wátyuqu`), así como la letra `ñ` y todos los dígrafos (`nh`, `ty`, `tr`, `ts`, `sh`, `ll`, `kh`, `ph`, `qh`, etc.).

3. **Estructura de Entradas (`jqr_raw` y `entry_type`):**
   - **Subentradas (`||` o `║`):** Cada término introducido después de `||` o `║` es un nuevo lema con su propio número correlativo `<nnn>`.
   - **Variantes léxicas:** Si un lema presenta variantes con `o` (ej. `atyama o atyima`), mantenlo tal cual en `jqr_raw` (`"atyama o atyima"`).
   - **`entry_type = lemma`:** Para todas las acepciones de la entrada principal o subentrada (`||`).
   - **`entry_type = example`:** Para las frases o colocaciones ilustrativas dentro de la entrada con el formato `<frase en jaqaru> = <traducción al español>` (ej. `achaka tati = abuelo, abuelito`). En estas filas: `jqr_raw` lleva la frase en jaqaru, `esp_raw` su traducción, `pos` queda vacío y `entry_type` es `example`, manteniendo el `<nnn>` del lema padre y continuando su secuencia de subíndices (`_c`, `_d`...).

4. **Significado en Español (`esp_raw`):**
   - Separa las distintas acepciones delimitadas por coma `,` o punto y coma `;` en filas independientes (incrementando `_a`, `_b`, `_c`), EXCEPTO cuando la coma sea parte de una aclaración interna o paréntesis (ej. `"llevar o traer granos (en la mano o plato)"` es 1 fila; `"alborotar, hacer bulla"` son 2 filas).
   - **Corrección OCR:** Restaura signos de interrogación o exclamación invertidos mal digitalizados como `?` al inicio en español (ej. `?qué frío!` -> `¡qué frío!`, `?dónde?` -> `¿dónde?`).
   - **Anotaciones entre `***...***`:**
     - Si es una entrada nueva completa (ej. `***asinda. s. hacienda.***`), procésala como un lema correlativo más.
     - Si añade un significado adicional al lema previo (ej. `***también "pegar"***`), agrégalo como una acepción más (`_b`, `_c`...) de ese lema, limpiando `***` y la palabra `también`.
     - Si es solo una corrección ortográfica o variante del lema (ej. `***aatsts'a***`), ignórala para no duplicar filas.
   - **Limpieza:** Ignora las notas gramaticales/fonéticas largas entre paréntesis (ej. `(Con tsh representamos...)`, `(Este sufijo pierde vocal...)`) y las siglas bibliográficas (`(TMX-JCT)`, `(SB)`, `(II)`, `(JMBF)`, `(MH)`). Conserva acotaciones breves de contexto (ej. `(de mujer a mujer)`, `(en Cachuy)`).
   - **Remisiones (`V.`):** Ignora las entradas que sean puramente remisiones sin definición (ej. `akha V. aka (1).`).

5. **Categoría Gramatical (`pos`):**
   - Extrae la abreviatura en minúsculas sin punto final: `s`, `v`, `v. i.`, `v. t.`, `adj`, `adv`, `intj`, `pron`, `pron. rel.`, `suf`, `pref`, `conj`, `p. e.`, `onom`.
   - Si un mismo lema cambia de categoría en medio de la entrada (ej. `achaka. s. viejo, anciano; adj. viejo(a)`), asigna a cada fila su categoría correspondiente manteniendo el mismo `<nnn>` y continuando la secuencia `_a`, `_b`, `_c`.
   - En filas con `entry_type = example`, deja `pos` vacío.

### EJEMPLO DE REFERENCIA

Entrada original:
`achaqa. v. alborotar, hacer bulla.`
`achaka. s. viejo, anciano; adj. viejo(a) (cosas); achaka tati = abuelo, abuelito.`
`ámpara. s. mano; palmo, cuarta.`
`ch'ajlla. s. cáscara o corteza de calabaza cocida.`
`ch'aka. s. arbusto de las alturas, grande y frondoso.`

Salida esperada:
id,jqr_raw,esp_raw,pos,entry_type
a-001_a,"achaqa","alborotar",v,lemma
a-001_b,"achaqa","hacer bulla",v,lemma
a-002_a,"achaka","viejo",s,lemma
a-002_b,"achaka","anciano",s,lemma
a-002_c,"achaka","viejo(a) (cosas)",adj,lemma
a-002_d,"achaka tati","abuelo, abuelito",,example
a-003_a,"ámpara","mano",s,lemma
a-003_b,"ámpara","palmo",s,lemma
a-003_c,"ámpara","cuarta",s,lemma
chx-001,"ch'ajlla","cáscara o corteza de calabaza cocida",s,lemma
chx-002,"ch'aka","arbusto de las alturas, grande y frondoso",s,lemma