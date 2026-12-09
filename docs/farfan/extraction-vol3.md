# Extracción — Farfán, *Textos del Haqe-aru o Kawki*, Volumen 3

Script: `scripts/farfan_vol3.py` (pdfminer, `PDFPageAggregator`; ejecutar con
`python -I scripts/farfan_vol3.py` desde la raíz del repo).
Fuente: `data/raw/farfan-textos-haqe-aru-kawki-3.pdf` (16 páginas PDF = portada
+ pp. impresas 35–49). Salidas en `data/processed/farfan-textos/`.

## Método de extracción (layout-aware)

Todo el volumen está impreso a **dos columnas**; el texto fluye por la columna
izquierda completa (arriba→abajo) y continúa por la derecha, y de ahí a la
página siguiente. El `vol3.txt` preexistente seguía el orden del content-stream
del OCR, que **intercala los renglones de ambas columnas** (peor en pp. 39–43 y
47–49); por eso se re-extrajo desde el PDF con coordenadas:

1. Por página se recogen los caracteres (`LTChar`) de cada `LTTextLine`.
2. **Frontera de columnas**: se calcula por página como el punto medio entre
   la moda del `x0` de las líneas de la columna derecha (líneas que terminan
   lejos a la derecha) y el `x1` máximo de las líneas de la izquierda. Cada
   carácter se asigna a una columna por el centro de su caja (algunas
   `LTTextLine` del OCR abarcan las dos columnas de un mismo renglón y hay que
   partirlas por carácter).
3. **Orden de lectura**: columna izquierda arriba→abajo, luego la derecha;
   los segmentos del mismo renglon (misma y ±3 pt) se unen por orden de x.
4. Verificación contra el scan (render de la página): el canal físico entre
   columnas está vacío y las palabras partadas con guion continúan al otro
   lado — p. ej. en p. 39 la columna derecha termina en «…nirpapahshi. Uk-» y
   la izquierda de p. 40 empieza «machawa…» («Uk-machawa»), y «Irpreutna
   yanptaki; atch-» continúa «kanqa…» («atchkanqa» = ‘mi abuelo’).

Las **páginas mixtas** (cuerpo + glosario) se parten por la cabecera
«GLOSARIO» (con misread «GLOSAmO» en p. 48): el cuerpo queda por encima y el
glosario por debajo. La p. 49 (PDF p15) es solo glosario.

## Reglas post-OCR aplicadas

Conservadoras: no se inventa texto; lo dudoso se marca `doubtful-ocr` en
`notes`. Las correcciones se documentaron primero en `inventory-vol3.md`.

| Patrón (OCR) | Corrección | Nota |
|---|---|---|
| `(\w)-` a final de línea, secciones X.1/X.3 | unir sin guion («shiuk-pha»→`shiukpha`) | partición de palabra |
| `(\w)-` a final de línea, sección X.2 | unir **conservando** el guion («ha-escuchado») | el guion es frontera de morfema del calco |
| `Ul<:.` / `Ul<::.` | `Uka` | |
| `Bilr.:awa` | `Vilcawa` | |
| `gan . n . sk<}qtha` | `gannaskaqtha` | arriesgada |
| `hayr-1{ipakya` | `hayripakya` | |
| `Ot))` | `(10)` (marcador de unidad) | arriesgada |
| `<?)` | `(7)` (marcador de unidad, 16.3) | arriesgada |
| `c06né` / `naCí` | `cociné` / `nací` | |
| `eEcuela` / `ascuela` / `esc\1ela` | `escuela` | |
| `asm!tada` | `asustada` | |
| `KachlL]` | `Cachuy` | |
| `nánq'cu;u` | `nanq'a` | arriesgada |
| `Qachisman: a` | `Qachismana` | arriesgada |
| `Tradu.cdón` / `ilbre` | `Traducción` / `libre` | |
| `Sanab ria` | `Sanabria` | |
| `abue-Io` | `abuelo` | |
| `A.>/-nomás` | `Así-nomás` | |
| `lB años` | `18 años` | |
| `iscuiiscuilaru` | `iscui-iscuilaru` | arriesgada |
| `killcha1hwa` | `killchathwa` | arriesgada |
| `man ;n. kin. nqa` | `mankinna` | arriesgada |
| `KA WKI` / `XXIIl` / `XXlII` / `XXIIf` / `riEL` / `rEXTOS` | `KAWKI` / `XXIII` / `DEL` / `TEXTOS` | cabeceras |
| `lS` a inicio de línea | `15` | |
| folio «18.» + «l.-» | texto **16.1** | el folio 18 es el relato 16 |
| puntos espurios en tokens jaqaru (solo X.1): `n. a`→`na`, `n. qa`→`nqa`, `n. ki`→`nki`, `k. k`→`kk`, `ch. k`→`chk`, `an. a`→`ana`, `n . qa`→`nqa` | | no se aplican a X.2/X.3 |

Además se eliminan del flujo: cabeceras/pies («TEXTOS… HAQE-ARU», «REVISTA
DEL MUSEO… TOMO XXIII», números de página), la portada, las líneas de
informante («(Informante…»), la nota al pie de la p. 44 («Enquietaba…» =
sonsacar, inducir — extraída a esta documentación, no al corpus) y los
segmentos de puro ruido («'-», «'-o», «¡.», «(:fn», «'.'»).

`notes=doubtful-ocr` se asigna cuando la unidad recibió una corrección
arriesgada o conserva residuo sospechado (`< > { } [ ] | �`).

## Glosarios comparativos extraídos

| Glosario | Página impresa (PDF) | Columnas | Entradas |
|---|---|---|---|
| 1 | p. 45 (PDF p11, bajo el fin de 16.3) | Castellano / Tupi / Cachuy | 14 |
| 2a | p. 48 (PDF p14, bajo el fin de 17.3) | Español / Tupi / Canchán | 19 |
| 2b | p. 49 (PDF p15, página completa) | Español / Tupi / Canchán | 30 |

Límites x (pt) entre las tres columnas, medidos sobre el PDF (mitad del canal
vacio; resolución manual): p11 = 220/330, p14 = 214/329, p15 = 198/300.
Salida: `vol3.lemas-glosario.csv` (`esp,jqr,kawki`; Tupi→`jqr`,
Cachuy/Canchán→`kawki`), texto RAW sin normalizar.

**Pendiente documentado**: el archivo tiene 67 filas; ~63–64 son entradas
reales y 3–4 son filas de cabecera/residuo que el filtro no retuvo porque
comprueba pertenencia exacta de elemento en la lista en vez de subcadena
(p. ej. `['', 'GLOSARIO COMPARATIVO', '']`, `['', 'GLOSAmO COMPARATIVO', '']`
y `["'rEXTOS DEL HAQE-ARU O KAWKI", '', '49']`). Corrección pendiente: usar
`any(w in celda for celda in fila …)`.

## Otros hallazgos / limitaciones

- El OCR duplica algunos renglones con lecturas distintas (p. ej.
  «parpkunxa» junto a «p a k s h i P ha» en 14.1); los duplicados quedan como
  residuo RAW en la unidad afectada (marcada `doubtful-ocr`).
- 13.1 perdió el marcador «(2)» en el original/OCR: su unidad 1 cubre el
  contenido de las unidades 1–2 de 13.2/13.3.
- 16.2 no trae el marcador «(8)» (el contenido está dentro del (7)); 16.1 sí
  lo tiene → 16.1 tiene 30 unidades y 16.2, 29.
- 14.3 (traducción libre) condensa las 12 unidades de 14.1 en ~5 párrafos con
  numeración propia; ver `alignment-vol3.md`.
