# Inventario — Farfán, *Textos del Haqe-aru o Kawki*, Volumen 3

Fuente: `data/raw/farfan-textos-haqe-aru-kawki-3.pdf` (16 páginas PDF).
Texto extraído: `data/processed/farfan-textos/vol3.txt` (UTF-8, páginas separadas por `\x0c`).
Publicación original: *Revista del Museo Nacional*, Tomo XXIII (continuación; el volumen
cubre las páginas impresas 35–49 más una portada). El volumen 3 no trae prólogo: la
procedencia de cada texto se deduce del encabezado de informante y de los glosarios
comparativos.

## Catálogo de relatos

| Nº | Título | Páginas impresas (PDF) | Variedad | Evidencia |
|----|--------|------------------------|----------|-----------|
| 13 | Autobiografía (Eloy Zanabria) | 35–37 (p2–p4) | Tupe = jaqaru | Encabezado: «(Informante Eloy Zanabria, de Tupe)»; 13.3: «Yo nací en mi pueblo de Tupe». |
| 14 | La Siembra de Maíz (Abad Valerio Payano) | 37–38 (p4–p5) | Tupe = jaqaru | Encabezado: «(Informante: Abad Valerio Payano, de Tupe)». |
| 15 | Autobiografía (Lino Negrón Casas) | 38–43 (p5–p10) | Por determinar (probablemente Tupe = jaqaru) | El encabezado no indica lugar. Evidencia interna: menciona Catahuasi y Mática (anexos de Tupe), Chupaca, Huancayo, Yauyos, Aysa, Cañete. Sus formas coinciden con la columna «Tupi» de los glosarios comparativos: «Ukathwa/Ukatqa» ~ Tupi «Ukata» (frente a Cachuy «Uwata»); «ak.kyechatha» ~ Tupi «Ukyechata» (frente a Cachuy «Ukichata»). |
| 16 | Autobiografía (Apolonio Castro) | 43–45 (p10–p12) | Cachuy = kawki | 16.3 termina «…trabajar en este pueblo de Canchán» (caserío del área de Cachuy). El Glosario Comparativo 1 (Castellano/Tupi/Cachuy) muestra las formas del texto en la columna Cachuy: texto «Uwata», «hayllatriwak.kye», «hak.kipriwaxa», «shink.kaxa» = columna Cachuy, no Tupi («Ukata», «hayllatkaktkye», «hak.ki pirwaktha», «shi.nkahfha»). |
| 17 | Autobiografía (Federico Asencio Jousi) | 46–49 (p13–p16) | Cachuy = kawki | El propio texto: «Yúrauta markna Kachuy» («Nací en mi pueblo de Cachuy»). El Glosario Comparativo 2 (Español/Tupi/Canchán) confirma: las formas del texto están en la columna Canchán («Ukichata akshuta» vs Tupi «Ukyechata hakshutha»). |

Distribución: 2 textos jaqaru seguros (13, 14), 1 probablemente jaqaru (15, por confirmar),
2 textos kawki (16, 17). **No mezclar** los textos 16 y 17 con los de Tupe en el corpus
paralelo sin marcar la variedad.

## Estructura

Cada relato sigue el mismo esquema en tres secciones, con los mismos números de párrafo
en las tres versiones (alineación párrafo a párrafo posible):

- **X.1** — texto original en jaqaru/kawki, con el informante entre paréntesis. Párrafos
  numerados «(1)», «(2)»… y, en 13, 15, 16 y 17, secciones internas del hablante
  («1.», «2.», «3.», «4.») que también se repiten en las traducciones.
- **X.2** — «Traducción Literal»: calco morfema a morfema con guiones
  («dos-diez-cinco día Junio-en»).
- **X.3** — «Traducción Libre»: traducción española fluida, con los mismos números de
  párrafo.

Ejemplo (texto 13, párrafo inicial):

- 13.1: «Naqa yuriutha markana shiukpha Tupi may qaqna Warkusa, paktrunka-pitchqa suru Junina maskipna.»
- 13.2: «Yo-pues nací llamado Tupe una quebrada Warkusa, dos-diez-cinco día Junio-en había-pasado.»
- 13.3: «Yo nací en mi pueblo de Tupe en una quebrada (llamada) Warkusa un día de 25 de junio.»

Ejemplo (texto 17, párrafo inicial):

- 17.1: «Yúrauta markna Kachuy kikip markata»
- 17.2: «Nací pueblo-mío-en Cachuy mismo»
- 17.3: «Nací en mi pueblo mismo de Cachuy»

Además, tras los textos 16 y 17 hay dos **Glosarios Comparativos** en tres columnas
(Castellano/Español – Tupi – Cachuy/Canchán) que traducen palabras y frases del relato a
la otra variedad (ver sección Lemas).

## Calidad OCR

El OCR es en general legible pero ruidoso. Problemas observados:

1. **Guiones de partición de línea**: «shiuk-pha» (→ *shiukpha*), «maskip-na» (→ *maskipna*),
   «Sana-b ria» (→ *Sanabria*), «escui-iscuilaru». Ojo: muchos guiones internos SÍ son
   morfemas reales del calco literal («dos-diez-cinco») y no deben eliminarse.
2. **Puntos y espacios espurios dentro de palabras jaqaru** (muy frecuentes):
   «markan. a» (→ *markana*), «n . qa» (→ *nqa*), «ak. n. a» (→ *akna*),
   «man ;n. kin. nqa» (→ *mankinna*), «uk . killchatha», «KachlL]» (→ *Cachuy*).
3. **Misreads de caracteres**: «naCí» (→ *nací*), «Ul<:. killchatha» (→ *Uka killchatha*),
   «Bilr.:awa» (→ *Vilcawa*), «gan . n . sk<}qtha» (→ *gannaskaqtha*),
   «hayr-1{ipakya» (→ *hayripakya*), «Ot))» (→ *10*), «c06né» (→ *cociné*),
   «ascuela / eEcuela / esc\1ela» (→ *escuela*), «asm!tada» (→ *asustada*).
4. **Misreads de encabezados y numeración**: «18. l.-Autobiografía» es el texto **16**;
   «lS . 3.» es **15.3**; «Tradu.cdón» (→ *Traducción*), «ilbre» (→ *libre*),
   «KA WKI» (→ *KAWKI*), «XXIIl / XXlII / XXIIf» (→ *XXIII*), «riEL / rEXTOS»
   (→ *DEL / TEXTOS*), «4S» (→ *45*).
5. **Signos glotalizados/aspirados**: en general se conservan («nashch'aka», «ch'ukupha»,
   «q'axa», «hallq'okunxa», «ch'ipipsa»), pero hay daños puntuales: «nánq'cu;u»
   (→ *nanq'a*), «Qachisman: a» (→ *Qachismana*). La aspiración «''» es rara en este volumen.
6. **Columnas entrelazadas (peor problema)**: en las pp. 39–43 (texto 15) y 47–49, el OCR
   intercala líneas de las dos columnas de la página original (texto 15.1 mezclado con
   15.2/15.3; literal mezclado con libre). Ej.: en p6 (p. 39) se lee
   «4.- Yauyina yatkin.n.qa may si-macha…» intercalado con «2.-Naqa uk.killcha1hwa utasktha…».
   No es reparable con regex: requiere reordenar contra la imagen de la página.
7. **Notas al pie mezcladas en el flujo**: «1. Enquietaba (inquietaba) de uso amplio…»
   aparece en medio de la p. 44 entre 16.1 y 16.2.
8. **Líneas de solo ruido**: «'-», «'-o», «¡.», «·», «(:fn», «A.>/-nomás», «\'.'».

## Reglas post-OCR propuestas

1. `(\w)-\n` → unir sin guion (solo guion a final de línea): «shiuk-\npha» → «shiukpha».
   No tocar guiones internos de la Traducción Literal (son morfemas).
2. Eliminar cabeceras/pies corrientes: líneas `TEXTOS (riEL|rEXTOS|DEL) HAQE-ARU O KA ?WKI`,
   `REVISTA DEL MUSEO ?'?NACIONAL.- ?TOMO XX[Il]+`, y números de página sueltos
   (`^\d{1,3}$`, `4S`).
3. Puntos espurios en tokens jaqaru: secuencias conocidas `n. a`→`na`, `n. qa`→`nqa`,
   `n. ki`→`nki`, `. n.`→`n.`, `k. k`→`kk`, `ch. k`→`chk`, `an. a`→`ana`
   (aplicar solo dentro de tokens minúsculas, no tras punto final real).
4. Mapa de misreads: `Ul<:.`→`Uka`, `<}`→`a`, `1{`→`ri` (contextual «hayr-1{ipakya»→«hayripakya»),
   `Ot))`→`10`, `lS`→`15`, `lB`/`1B`→`18`, `XXIIl|XXlII|XXIIf`→`XXIII`, `KA WKI`→`KAWKI`,
   `riEL`→`DEL`, `rEXTOS`→`TEXTOS`, `Tradu.cdón`→`Traducción`, `ilbre`→`libre`,
   `naCí`→`nací`, `c06né`→`cociné`, `ascuela|eEcuela|esc\1ela`→`escuela`,
   `asm!tada`→`asustada`, `KachlL]`→`Cachuy`.
5. Corrección contextual de encabezados: «18. l.-Autobiografía» → «16.1.-Autobiografía»
   (los siguientes son 16.2 y 16.3).
6. Reparar glotales dañadas caso a caso: «nánq'cu;u»→«nanq'a», «Qachisman: a»→«Qachismana».
7. Eliminar líneas de solo puntuación/ruido (`^['"·.,;:!)-]+$`, «¡.», «'-o», «(:fn»).
8. Reordenar manualmente las columnas entrelazadas de las pp. 39–43 y 47–49 contra el PDF
   (no automatizable); marcar esos rangos de página como «requiere revisión manual».
9. Extraer la nota al pie («Enquietaba…») a metadatos, no dejarla en el flujo del texto.

## Lemas

El volumen no trae un glosario general tipo diccionario, pero sí **dos glosarios
comparativos** con léxico útil (pares Tupi ↔ Cachuy/Canchán alineados al castellano):

1. **Glosario Comparativo 1** (tras el texto 16, p. impresa 45, PDF p12): tres columnas
   «Castellano / Tupi / Cachuy», ~16 entradas (frases del texto 16 con su equivalente en
   la otra variedad).
2. **Glosario Comparativo 2** (tras el texto 17, pp. impresas 48–49, PDF p15–p16): tres
   columnas «Español / Tupi / Canchán», ~29 entradas.

Ambos son directamente aprovechables como pares léxicos jaqaru–kawki–español (con las
mismas reglas de limpieza OCR). Además hay una nota léxica al pie en la p. 44
(«enquietaba / inquietaba = sonsacar, inducir»).
