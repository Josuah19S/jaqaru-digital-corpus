# Extracción — Farfán, *Textos del Haqe-aru o Kawki*, Volumen 2

Script: `scripts/farfan_vol2.py` (ejecutar desde la raíz del repo:
`python -I scripts/farfan_vol2.py`). Fuente: `data/raw/farfan-textos-haqe-aru-kawki-2.pdf`
(14 páginas, capa de texto OCR). El texto crudo preexistente
`data/processed/farfan-textos/vol2.txt` NO se usa como entrada: el script parte
del PDF con **pdfminer a nivel de carácter** (LTChar), porque la capa OCR
revuelve el orden de lectura (ver §1).

## 1. Reconstrucción del orden de lectura

La revista está compuesta a **dos columnas** y la capa OCR tiene tres defectos
que rompen cualquier extracción ingenua (es lo que hace ilegible a `vol2.txt`):

1. Los fragmentos de texto no siguen el orden de lectura (el flujo del PDF
   salta entre posiciones arbitrarias de la página).
2. A veces una «línea» del OCR atraviesa ambas columnas y mezcla texto
   español y jaqaru en la misma cadena.
3. Algunos fragmentos tienen coordenada Y errónea (aparecen desplazados
   verticalmente respecto de su posición impresa, verificable en el escaneo).

Solución implementada:

- Se extraen **caracteres individuales** con coordenadas (pdfminer, `LTChar`).
- Umbral de columna X calculado por página a partir de las cajas de línea del
  propio OCR: `L1` = borde derecho de las líneas claramente de la izquierda,
  `R0` = borde izquierdo de las claramente de la derecha (excluyendo las
  cabeceras de revista, que cruzan el hueco central); umbral = `(L1+R0)/2`.
- Cada carácter se clasifica por columna; dentro de cada columna se agrupa en
  filas por coordenada Y (ventana de 5 pt; el paso de línea es ~12 pt) y se
  ordena por X. Las filas basura de ≤2 caracteres (restos de chars con Y
  errónea) se fusionan con la fila anterior si están a <8 pt.
- Orden de lectura: columna izquierda completa (arriba→abajo) y luego columna
  derecha, página por página. Verificado contra el escaneo de la p. 63.

## 2. Reglas post-OCR aplicadas

Conservadoras: `jqr_raw`/`esp_raw`/`gloss_raw` conservan el OCR con solo las
correcciones siguientes; nada se inventa y lo dudoso queda marcado
`notes=doubtful-ocr`.

### 2.1 Estructurales (antes de segmentar)

| Patrón (OCR) | Corrección | Nota |
|---|---|---|
| Cabeceras «REVISTA DEL MUSEO NACIONAL…», «TEXTOS DEL HAQE-ARU…», «DEL HAQE-ARU O KA WKI», fragmentos partidos entre columnas («'74 REV») | eliminadas | 25 líneas de cabecera/folio/ruido |
| Folios sueltos («62», «lS4»=64, «63 :», «6G»=66, «71 : . .'») | eliminados | banda superior de página (y>640) sin minúsculas |
| Marcas de margen del escaneo (x<40: «I», «l», «r», «·») | eliminadas | ruido del borde de la página |
| «(Continuación)» / «(Continuará)» | eliminadas | marcas editoriales |
| Notas al pie 1–4 del texto 8, 1–2 del texto 10, 1 del texto 11, 1 del texto 12 | reubicadas en `vol2.footnotes.txt` | el OCR las intercala en medio del flujo |
| Nota editorial sin número de 9.1 («(Las costumbres comienzan desde (más)») | reubicada en `vol2.footnotes.txt` | visible en el escaneo de la p. 63 |
| Líneas de título e informante tras cada cabecera X.1 | reubicadas en `vol2.footnotes.txt` | p.ej. «(Informante: Apolonio Zanabria, de Aysa)» |
| Superíndices de nota al pie pegados a palabra («uktqkiwa;3», «uksapha4», «Halshutha1», «mayankuna2'») | dígito eliminado | solo dígito inmediatamente tras letra/minúscula |
| Guiones de partición de línea («shun-/sanwa» → shunsanwa) | unidos sin guion | **solo en .1 y .3**; en .2 los guiones son glosas morfémicas y se conservan (regla 2 del inventario) |
| Rayas basura «=---», «--», «:-», «'''» | colapsadas a «-»/«'» | |

### 2.2 Misreads documentados (sustitución literal)

| Patrón | Corrección | Evidencia |
|---|---|---|
| `I::"w::aqa` | Iwaqa | inventory-vol2.md («lectura real») |
| `WCi` | wa | 8.1(1), «mucht'ktan-WCi» → mucht'ktanwa |
| `NcEOtros` | Nosotros | 8.2, inicio de unidad |
| `Dsspués` / `D3spués` / `DEspués` | Después | misread de «e» |
| `Ds sde` | Desde | 11.3(25) |
| `Eolo` | solo | 11.3(23), «me quedé Eolo» |
| `mÚIió` | murió | 11.3(23) |
| `lIevóme` | llevóóme→llevóme | 11.2(18) |
| `tomarón` | tomaron | 10.3(4) |
| `escogierori` | escogieron | 11.3(20) |
| `exanlina` | examina | 10.3(5), «exanlina-ron» |
| `€'n'` | en | 11.3(25), apóstrofo con ruido |
| `man. atha` | manatha | 9.1(1), confirmado en el escaneo |
| `hayllatkat-f` | hayllatkat | 12.1(4), marca de nota al pie pegada |
| `29 Año` / `39 Año` / `59 Año` / `19 Año` | 2º/3º/5º/1º Año | ordinales º leídos como 9; verificado contra la traducción libre (Segundo/Tercer/Quinto/Primer Año) |
| `2" Añina` / `3" Añunkin` / `i" Año` / `5" Añu` | 2º/3º/1º/5º Año | º leído como comilla |
| `tatan.nqa`, `maman.a`, `hak.kuna`, `k'ik.kuna`, `Tatan . nqa`, `maman . nqa` | tatanqa, mamana, haqkuna, k'ikuna | puntos intrapalabra (vocal «a» leída como punto); lista blanca del inventario |
| resto de puntos intrapalabra (`([a-záéíóúñ])\.([a-záéíóúñ])`) | punto eliminado | regla general; **marca `doubtful-ocr`** |
| `uk. ` (seguido de minúscula) | uka | «uk. hama» → «uka hama» |
| `utautha/8)` | utautha (8) | 10.1(7): el marcador «(8)» leído como «/8)» |
| `;O 1)` | (11) | 12.3(10): el marcador «(11)» leído como «;O 1)» |

**Decisión: topónimos NO normalizados.** El inventario propone `¡upi|Tupi|Túpi →
Tupe`, pero el impreso usa grafías variables («Tupi», «Tupe», «Tupna»…) y parte
de esas formas van dentro de palabras jaqaru con sufijos («Tupinwa»,
«Tupinachkanqa»). Corregir inventaría grafía donde el original es inconsistente;
se documenta la inconsistencia y se deja el OCR (solo se corrige «¡upi», garble
de signo, en la línea de informante descartada).

## 3. Estadísticas de ruido

| Métrica | Valor |
|---|---|
| Líneas reconstruidas (total, 14 páginas) | 1241 |
| Cabeceras de revista / folios / ruido de margen eliminados | 25 líneas |
| Líneas de notas al pie + nota editorial reubicadas | 12 |
| Pares .1↔.3 (aligned) | 73 (40 marcados `doubtful-ocr`) |
| Pares .1↔.2 (gloss) | 79 (42 marcados `doubtful-ocr`) | 
| Unidades monolingües | 6 (5 `doubtful-ocr`) |
| Marcadores de unidad renumerados por heurística OCR | 8 |

El 55 % de las unidades lleva `doubtful-ocr`, sobre todo por la regla general de
puntos intrapalabra (frecuente en 11.x y 12.x: «qellqan.a», «pan.n.arkuna»…)
y por los marcadores renumerados. Es deliberado: se prefiere marcar a adivinar.

## 4. Casos borde

1. **Texto 9 sin «9.3» etiquetado.** La columna derecha de la p. 63 (impresa)
   contiene una traducción libre del texto 9 **sin cabecera de sección**. Su
   numeración interna además diverge de la de 9.1 (dos marcadores «(2)»).
   Verificado visualmente en el escaneo. Decisión: se aparta íntegra en
   `vol2.footnotes.txt` y NO se alinea (ver `alignment-vol2.md`).
2. **Fragmentos con Y errónea en 9.1.** El fragmento «(3) Antrathri watawa
   hakir-» está desplazado verticalmente en la capa OCR: la unidad 3 de 9.1
   arranca donde el OCR lo ubica y absorbe el final de la unidad 2
   («qaywata. Utapsa akna…»). El límite 2/3 de 9.1 queda por tanto desplazado
   respecto del calco 9.2; unidades 2–3 marcadas `doubtful-ocr`.
3. **El calco y el jaqaru discrepan en el límite 3/4 de 9.1/9.2** (los muros
   «Yakirkawatawa…» abren la unidad 4 en 9.1 pero cierran la 3 en 9.2). Se
   alinea por el número impreso en cada sección; la discrepancia es del
   original, no del pipeline.
4. **«(22)» dentro del paréntesis del año en 11.1(21)** («(waranqa-isqon-
   patraka-kims. 1935 (22) trunka-pichqani)»): el marcador cae dentro del
   paréntesis del año y adelanta el inicio de la unidad 22. Alineación por
   número intacta; texto crudo con ruido.
5. **12.3 omite el marcador (3) de su sub-relato 3** (la banda de músicos):
   el contenido de la unidad 3 queda dentro de la 2 en la traducción libre,
   así que 12.1 sub-3 u3 no tiene par .3 y queda como monolingual.
6. **Marcadores con dígito caído**: «(1)» por «(11)», «(3)» por «(13)»,
   «(6)» por «(16)», etc. en 11.2/11.3. Heurística: se acepta el marcador si
   coincide con el dígito de unidades del número esperado (≥10) y se marca
   `doubtful-ocr`. Los 8 casos quedan marcados.
7. **Guiones morfémicos de .2 al final de línea** («Churchu- de», «por- la»):
   en las glosas no se distingue mecánicamente partición de guion morfémico,
   así que en .2 los guiones de fin de línea se dejan visibles
   («ca- sas», «Churchu- de»). Documentado como límite conocido.
8. **Cabeceras de sección con prefijo de ruido** («s,eu- lG.2.-Yo nací»): la
   detección tolera hasta 15 caracteres de ruido antes del patrón `N.M.`.

## 5. Salidas

- `data/processed/farfan-textos/vol2.aligned.csv` — 73 pares .1↔.3
- `data/processed/farfan-textos/vol2.gloss.csv` — 79 pares .1↔.2
- `data/processed/farfan-textos/vol2.monolingual.csv` — 6 unidades .1 sin .3
- `data/processed/farfan-textos/vol2.footnotes.txt` — notas al pie, nota
  editorial, informantes y traducción libre no etiquetada del texto 9.

Todas UTF-8 sin BOM. Verificación integrada en el script (asserts): filas > 0,
número exacto de columnas (7/4/5) y `unit_id` únicos por archivo.
