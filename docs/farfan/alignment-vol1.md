# Alineación — Farfán, *Textos del Haqe-aru o Kawki*, Volumen 1

Produce `data/processed/farfan-textos/vol1.aligned.csv` (X.1↔X.3),
`vol1.gloss.csv` (X.1↔X.2) y `vol1.monolingual.csv` (unidades X.1 sin ningún
par), a partir de la extracción de `scripts/farfan_vol1.py`
(ver `extraction-vol1.md` para el post-OCR).

## 1. Método

Cada sección se divide en unidades por su marcador «(N)» (reparado según la
secuencia, ver extraction-vol1.md §2.4) y las secciones se **alinean por número
de unidad**: la unidad n de X.1 se empareja con la n de X.2 (glosa) y con la n
de X.3 (traducción libre). El texto previo al primer marcador de una sección
cuyo primer marcador es «(2)» se asigna a la unidad 1 (inferido, marcado
`doubtful-ocr`); si el primer marcador es «(1)» pero está desplazado a mitad de
oración (6.1), el texto inicial se antepone a la unidad 1.

En el **relato 7** las tres secciones tienen subsecciones numeradas internamente
(1. escuela/mocedad, 2. pastoreo y familia, 3. comercio de ganado) que
reinician la numeración; la alineación es por **(subsección, número)** y el
`unit_id` aplana las subsecciones según los recuentos de la sección X.1:
sub1 → u001–u005, sub2 → u006–u020, sub3 → u021–u022.

`unit_id` = `v1-t{NN}-u{NNN}`; `lang` según el inventario (Tupe = jqr;
relatos 2–3 `undetermined`: el informante, Vicente Casanova, no tiene lugar
de origen en el vol. 1); `type` = `sentence`. `notes` = `doubtful-ocr` cuando
cualquier lado del par requirió reparación (número inferido, marcador
reparado/rechazado, hueco, límite manual o desplazado).

## 2. Pares obtenidos por relato

| Relato | Título | lang | Unid. X.1 | Pares X.1↔X.3 (aligned) | Pares glosa X.1↔X.2 | Monolingüe |
|---|---|---|---|---|---|---|
| 1 | La Washwa y la Zorra | jqr | 20 | 9 | 20 | 0 |
| 2 | El Cóndor y el Zorro | undetermined | 8 | 4 | 8 | 0 |
| 3 | El Cuye y el Zorro | undetermined | 4 | 4 | 4 | 0 |
| 4 | El Cóndor y el Zorro | jqr | 9 | 9 | 9 | 0 |
| 5 | El Cuye y la Vieja | jqr | 11 | 11 | 11 | 0 |
| 6 | La Zorra y la Washwa | jqr | 13 | 13 | 13 | 0 |
| 7 | Autobiografía (Pablo Payano) | jqr | 22 | 22 | 22 | 0 |
| **Total** | | | **87** | **72** | **87** | **0** |

Unidades por sección (numeración consecutiva en todas, verificado):
1.1/1.2 = 1–20, 1.3 = 1–9 · 2.1/2.2 = 1–8, 2.3 = 1–4 · 3.x = 1–4 ·
4.x = 1–9 · 5.x = 1–11 · 6.x = 1–13 · 7.x = sub1 1–5, sub2 1–15, sub3 1–2
(7.3 sub2 llega a 16).

De las 159 filas de aligned+gloss, 48 llevan `notes=doubtful-ocr`.

## 3. Unidades sin par y por qué

- **Ninguna unidad jaqaru quedó sin par**: toda unidad de X.1 tiene al menos
  glosa (X.2 es completa en los 7 relatos), así que
  `vol1.monolingual.csv` queda **solo con la cabecera** (0 filas). Es un
  resultado, no un fallo: el corpus monolingüe del vol. 1 es vacío.
- **1.1 u10–u20 no tienen traducción libre**: 1.3 condensa las 20 oraciones
  jaqaru en 9 párrafos numerados; esas unidades sí tienen glosa, así que
  aparecen en `vol1.gloss.csv` pero no en `vol1.aligned.csv`.
- **2.1/2.2 u5–u8 y 2.1 u1** (análogo): 2.3 solo numera 1–4.
- **7.3 sub2 u16** («Cuando mi mujer estaba ordeñando…») no tiene
  correspondiente jaqaru: la glosa 7.2 (15) cubre el contenido de 15 y 16
  juntos. Se descarta (no hay columna para texto español sin par en los
  esquemas); es la única unidad X.2/X.3 sin pareja del volumen.

## 4. Decisiones

1. **Límites restaurados con la sección paralela como evidencia** (2 casos,
   ambos `doubtful-ocr`): 1.1 u11 (el marcador se perdió; frontera en
   «Watchwaqa ish ch'ipkunaushqa», confirmada por la glosa 1.2 (11)) y 5.2 u10
   (el marcador (10) quedó desplazado tras la u11; frontera en «Car- ':Un
   batán», confirmada por 5.3 (10)). No se inventa texto: solo se decide dónde
   cae la frontera.
2. **Marcador «(S?» → «(8)»** en 7.3 sub2, reparación manual justificada por
   la secuencia (7)…(9).
3. **Sin deducción de fronteras por contenido en el resto de casos**: donde el
   marcador se perdió y no hay evidencia clara (1.1 u17–u19), el texto queda
   completo dentro de las unidades colindantes y se marca `doubtful-ocr` para
   revisión humana, en vez de arriesgar un corte equivocado.
4. **La canción «Sursalitu»** (en español) queda dentro de la unidad 5 de la
   subsección 1 del relato 7 en las tres secciones, como la imprime la fuente.
5. **Relatos 2–3 = `undetermined`**: el vol. 1 no indica el origen de Vicente
   Casanova; el inventario lo documenta como candidato a Cachuy (kawki).
   Verificar en los vols. 2–3 o en la bibliografía (Hardman) antes de
   reclasificarlos.
6. **No se deduplican** los relatos 1/6 ni 2/4 (versiones de la misma historia
   con informantes distintos): la redacción jaqaru difiere y así lo aconseja el
   inventario.
