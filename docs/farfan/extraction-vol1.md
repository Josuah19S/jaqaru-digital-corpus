# Extracción — Farfán, *Textos del Haqe-aru o Kawki*, Volumen 1

Script: `scripts/farfan_vol1.py` (ejecutar desde la raíz del repo:
`python -I scripts/farfan_vol1.py`). Fuente: `data/raw/farfan-textos-haqe-aru-kawki-1.pdf`
(15 páginas, capa de texto OCR; cada página del PDF = una del artículo, pp. 77–91).
El texto crudo preexistente `data/processed/farfan-textos/vol1.txt` NO se usa como
entrada: el script parte del PDF con pdfminer.

Salidas: `vol1.aligned.csv` (X.1↔X.3), `vol1.gloss.csv` (X.1↔X.2),
`vol1.monolingual.csv` (unidades X.1 sin par) y `vol1.footnotes.txt`
(notas al pie separadas del cuerpo).

## 1. Reconstrucción del orden de lectura

La revista está compuesta a **dos columnas**. La extracción plana de pdfminer
(`extract_text`) respeta el orden de columnas en casi todo el vol. 1, pero se
verificó página por página que en cuatro páginas tiene defectos comprobados;
solo esas se re-extraen de forma **layout-aware** (constante
`PAGINAS_COLUMNAS` del script, índices 0-based):

| Página (art.) | Defecto de la extracción plana | Corregido con layout-aware |
|---|---|---|
| 78 | «traja-que?» (fin de la glosa 1.2 u2) desplazado tras el encabezado 1.2 | sí |
| 83 | «(lO)» = (10) de 5.1 desplazado dentro de la unidad (8) | sí |
| 85 | «cushtlaru.» y «(2)» de 6.1 invertidos dentro de la línea | sí |
| 86 | **Columnas intercaladas**: el encabezado «7.1.-Autobiografía» aparece después de su propio texto y de la canción «Sursalitu» | sí |

Método layout-aware (ver `extraer_columnas` en el script):

1. Se extraen las líneas de texto con coordenadas (`PDFPageAggregator`).
2. **Línea visual** = fragmentos con la misma coordenada y0 exacta (los
   fragmentos de una misma línea impresa comparten línea base; el OCR a veces
   parte «costal-mi- / traja-que?» en objetos separados).
3. El **punto de corte** entre columnas se calcula con los dos grupos (runs)
   más poblados de x0 mínimos: son los bordes izquierdos de las columnas
   (ignora valores aislados como números de página; probado en las 15 páginas).
4. La columna de una línea visual la decide el x0 de su fragmento más a la
   izquierda. Si una línea visual mezcla ambas columnas (colisión de y0 entre
   columnas, frecuente en la p. 86), los fragmentos que empiezan en el borde
   izquierdo **real** de la columna derecha se separan como línea propia de esa
   columna; los fragmentos intermedios (marcadores a mitad de línea, p. ej. el
   «(5)» de 6.1 en x=232) se quedan con su línea.
5. Orden de lectura: columna izquierda completa (arriba→abajo) y luego columna
   derecha.

En el resto de páginas la plana es correcta y se usa tal cual (verificado:
77, 79–82, 84, 87–91). En la p. 88 la plana deja fragmentos desordenados
dentro de líneas («Des-pués», «Pie-o dra-con») que la layout-aware no corrige
(su canal de columnas es demasiado estrecho para el detector); quedan como
ruido residual documentado (§5).

## 2. Reglas post-OCR aplicadas

Conservadoras: `jqr_raw`/`esp_raw`/`gloss_raw` conservan el OCR con solo las
correcciones siguientes; nada se inventa y lo dudoso queda marcado
`notes=doubtful-ocr`.

### 2.1 Estructurales (antes de segmentar)

| Patrón (OCR) | Corrección | Nº |
|---|---|---|
| Cabeceras «REVISTA DEL MUSEO NACIONAL…», «TEXTOS DEL HAQE-ARU…» | eliminadas | 27 líneas |
| Folios sueltos («78», «80 .», «' &2»=82, «.. 84», …) | eliminados | 12 |
| «(Continuará)» (fin de la autobiografía; sigue en vol. 2) | eliminada | 1 |
| Líneas de solo puntuación («. -», «\», «'») | eliminadas | — |
| Fragmentos de informante rotos por el OCR («(Infor-», «(Informante:» sueltos) | eliminados | 2 |
| Notas al pie lingüísticas (6) | reubicadas en `vol1.footnotes.txt` | 6 |
| Título + informante tras cada encabezado X.1 («El Cóndor y el Zorro.- (Infor- mante: …)») | eliminado (metadato; ya catalogado en el inventario) | 7 |
| Encabezados de sección corruptos («1 .2.-Traducción IHeral», «2. S.-», «S . l.-», «4..3.-», «5 . 1 _ -», «7. 2.- Tra ducción iiterai», «7.3.-Trad.ucción», «3.3.-'-Traducción»…) | normalizados a «N.M.-» | 15 |
| Encabezado de 6.2 perdido (solo quedó un «6.» suelto, pegado además al final de una línea de la otra columna) | «6.» eliminado y «6.2.-Traducción literal» reinyectado antes del inicio real de la sección | 1 |

### 2.2 Guiones, apóstrofos y ñ (solo sección X.1, texto jaqaru)

| Patrón | Corrección | Nº | Ejemplo |
|---|---|---|---|
| `(\w)-\n(\w)` guion de partición de línea | unidos sin guion (**solo X.1**; en X.2 los guiones son glosas morfémicas y en X.3 silabeo español legítimo, no se tocan) | 146 | «pampa- ru» → pamparu, «ch'ip- kuna» → ch'ipkuna |
| `-\s*'` apóstrofo huérfano tras guion de partición | eliminado (antes de unir) | 4 | «ch'ip- '» → ch'ip-, «Amuru- '» → Amuru- → Amurukiwa |
| `n.n.` / `.n.` / `n.`+minúscula (ñ leída mal) | ñ | 28 | «uk.n.» → ukña, «yan.n.a» → yaña, «akan.a» → akaña, «wakan.a» → wakaña |
| «Exa. min» (punto intrapalabra) | Examin | 1 | 7.1 (3): «Examin purpanqa» (Examen) |

### 2.3 Misreads del español (solo X.2/X.3; lista del inventario)

| Patrón | Corrección | Nº |
|---|---|---|
| naciBron | nacieron | 1 |
| mUChO[3 | muchos | 1 |
| encontrárons3 | encontráronse | 1 |
| qusdó | quedó | 1 |
| bebar | beber | 1 |
| pu3 s / puas | pues | 3 |
| pu·sde | puede | 1 |
| waE.hwa | washwa | 1 |
| Daspués / Dsspués | Después | 2 |
| Luepo / Lusgo | Luego | 2 |
| 1bq | Iba | 1 |
| vso | veo | 1 |
| IDee | lame | 1 |
| com3r | comer | 1 |
| cast311anc | castellano | 1 |
| aauardis nte | aguardiente | 1 |
| apreridía | aprendía | 1 |
| S-9 | se | 1 |

No se unifica `watchwa`→`washwa` (regla 7 del inventario): Farfán puede alternar
ambas grafías en el original impreso; se deja para la etapa de normalización.

### 2.4 Numeración de oraciones

El OCR destruye los marcadores «(N)». Regla implementada en `interpretar`:
cada candidato se decodifica con el mapa de caracteres del OCR
(O→0/1, l/I→1, S→5, W→9, «-»/«.» ignorados, «l» final pegada = ruido) y solo
se acepta si encaja en la **secuencia creciente** (prefiere n−1+1; si no, el
menor valor mayor que el anterior = hueco documentado; un dígito único tras
n≥9 se lee como decena perdida: «(1)» tras (10) = 11, «(5)» tras (14) = 15,
«(0)» tras (9) = 10). Marcadores reparados en esta ejecución:

| OCR | Valor | Dónde |
|---|---|---|
| (W) | 9 | 1.1 |
| 12. (sin paréntesis) | 12 | 1.1 (hueco: el (11) se perdió, ver §5) |
| OS) | 15 | 1.1 |
| (-l6) | 16 | 1.1 |
| (lO) | 10 | 5.1 y 7.3 |
| (l) | 1 / 11 | 6.1 (desplazado) y 6.1 tras (10) |
| (12 (sin cierre) | 12 | 6.1 |
| (I3) | 13 | 6.3 |
| (8l (sin cierre) | 8 | 7.1 sub2 |
| (5) | 15 | 7.1 sub2 |
| (0) | 10 | 7.2 sub2 |
| (1) | 11 | 5.3, 7.2 sub2, 7.3 sub2 |
| (IS) | 15 | 7.2 sub2 |
| (S? | 8 | 7.3 sub2 (reparación manual: la secuencia (7)…(9) lo confirma) |

Marcadores **rechazados** (su literal se elimina del texto y la unidad se
marca `doubtful-ocr`): «(19)» duplicado en 1.1 (línea repetida por el OCR) y
«(10)» de 5.2 desplazado tras la unidad (11) (ver §5).

## 3. Estadísticas de ruido de esta ejecución

- 146 uniones de guion de partición, 4 apóstrofos huérfanos, 28 ñ, 1 punto
  intrapalabra, 21 misreads del español (22 sustituciones).
- 6 notas al pie separadas; 27 cabeceras y 12 folios eliminados.
- 17 marcadores reparados, 2 rechazados, 25 unidades con número inferido del
  texto inicial (todas las «(1)» sin marcador: relatos 2–5 y las subsecciones
  del 7, más las secciones X.2/X.3 que empiezan sin «(1)»).
- 2 límites de unidad restaurados manualmente (§5) y 3 unidades marcadas por
  límites desplazados (§5).

## 4. La página 86 (caso especial)

La extracción plana intercala las dos columnas: el título «7.1.-Autobiografía»
aparece *después* de un fragmento de su propio texto y de la canción
«Sursalitu», y el flujo salta entre columnas línea a línea. No es corregible
con regex; se resolvió con la re-extracción layout-aware de §1, verificada
contra el texto: el orden reconstruido es encabezado → informante → (1)…(5) con
la canción → subsección 2 («2.-Waka awtiri…») → (1)…(4). El resto del relato 7
(pp. 87–91) se lee bien en la plana y se dejó así. Residuos de la p. 86 que la
re-extracción no puede arreglar (el OCR duplicó/movió líneas dentro de una
misma columna): un «tatanqa» duplicado dentro de 7.1 (1) y un «(Informante:»
suelto (eliminado como fragmento roto).

## 5. Casos borde

1. **1.1 u10/u11**: el marcador (11) se perdió; la unidad 11 empieza en
   «Watchwaqa ish ch'ipkunaushqa…» (la glosa 1.2 (11) dice «Washwa-pues sin
   pájaros-pues…»). Límite restaurado manualmente (`LIMITES_MANUALES`), ambas
   unidades marcadas `doubtful-ocr`. El «ish» intercalado es un fragmento
   duplicado por el OCR (aparece dos veces en la p. 78) y se conserva.
2. **5.2 u9/u10**: el marcador (10) quedó desplazado *tras* la unidad (11); su
   literal se rechaza y la unidad 10 se restauró en «Car- ':Un batán…»
   («Carga un batán…» en 5.3 (10)). Límite manual, `doubtful-ocr`.
3. **1.1 u17–u19**: el marcador «(18)» está desplazado una línea arriba en la
   capa OCR y hay una línea duplicada («Atuqo umqa-akiwi phiqotma»); el texto
   está completo pero el reparto entre unidades puede estar corrido. Sin
   cirugía: marcadas `doubtful-ocr` (`DUDOSOS_MANUALES`) para revisión humana.
4. **6.2**: del encabezado «6.2.-Traducción literal» el OCR solo conservó un
   «6.» (pegado además al final de una línea de la columna izquierda por una
   colisión de coordenada y). Se elimina el resto y se reinyecta el
   encabezado antes del inicio real de la sección (columna derecha de la p. 85).
5. **Ruido residual aceptado** (documentado, no corregido para no inventar
   texto): «fa Zorra (Infor» dentro de 1.1 u18 (fragmento del título caído en
   la otra columna); «watcb:w,9:qd» (= watchwaqa) en 1.1 u10; «qay- , llapnukha»
   (guion seguido de coma, no unible) en 1.1 u12; fragmentos desordenados
   dentro de líneas de 7.2 en la p. 88 («Des-pués», «Pie-o dra-con»); la
   alternancia watchwa/washwa; y las grafías de nombres propios garabateadas
   («ÍVIamanqa» = Mamapqa, «Milgariiuwanwa» = Melgarejo-wanwa).
6. **Canción «Sursalitu»**: está en español, pero la fuente la imprime dentro
   de los bloques 7.1/7.2/7.3 (unidad 5 de la subsección 1); se conserva
   dentro de esa unidad en las tres secciones, como en el original.
