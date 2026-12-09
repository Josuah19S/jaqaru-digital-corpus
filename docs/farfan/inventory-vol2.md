# Inventario — Farfán, *Textos del Haqe-aru o Kawki*, Volumen 2

Fuente: `data/raw/farfan-textos-haqe-aru-kawki-2.pdf` (14 páginas PDF, capa de texto OCR).
Texto extraído: `data/processed/farfan-textos/vol2.txt` (UTF-8, páginas separadas por `\x0c`).

El volumen corresponde al artículo publicado en la *Revista del Museo Nacional*, Tomo XXII,
páginas impresas **61–74**, con encabezado «(Continuación)»: continúa los textos 1–7 del
volumen 1 y termina con «(Continuará)» — los textos 13+ siguen en el volumen 3.

## Catálogo de relatos

| N.º | Título | Páginas (impresas) | Variedad | Informante |
|-----|--------|--------------------|----------|------------|
| 8 | **Ch'ipi** — «El Pácaro» | 61–63 | Tupe = jaqaru | Raúl Iturrizaga, de Tupe |
| 9 | «El Pueblo de Tupe» | 63–64 | Tupe = jaqaru | Ruperto Flores C., de Tupe |
| 10 | «Autobiografía» | 63–66 | Tupe = jaqaru | Ricardo Vega, de Tupe |
| 11 | «Autobiografía» | 66–70 | Aysa (anexo de Tupe) = jaqaru | Apolonio Zanabria, de Aysa |
| 12 | (título perdido en el OCR; autobiografía) | 70–74 | Tupe = jaqaru | Pedro Evangelista, de Tupe |

**Total: 5 relatos (numerados 8–12), todos de la variedad jaqaru de Tupe. Ningún texto
de Cachuy (kawki) en este volumen.**

### Evidencia del origen de cada texto

Cada relato abre con el nombre del informante y su lugar de origen:

- Texto 8: «(Informante: Raúl Iturrtzaga, de ¡upi)» — OCR de «de Tupe» (p. 61).
- Texto 9: «(Informante: Ruperto Flores C., de Tupi)» (p. 63).
- Texto 10: «(Informante: Ricardo Veqa, de Tupe)» (p. 63).
- Texto 11: «(Informante: Apolonio Zanabria, de Aysal)» (p. 66). Aysa es anexo de Tupe;
  su variedad es jaqaru (Cachuy es el pueblo kawki del distrito).
- Texto 12: «(Informante: Pedro Evangelista)» (p. 70); el propio texto dice «Naqa
  yuriuthwa Túpinwa...» («Yo nací en Tupe…», 12.2) y la traducción libre confirma
  «Nací en Tupi en 1899» (12.3).

«Cachuy» aparece solo como *lugar* (la boda de Zanabria «Casé en Cachuy», 11.3; y la gira
de la banda musical «a tocar en Cachuy», 12.3), nunca como origen de informante. El título
general «Haqe-aru o Kawki» cubre ambas variedades, pero el material de este volumen es
íntegramente jaqaru (Tupe/Aysa).

## Estructura

Cada relato N se divide en **tres secciones numeradas**, cada una con los mismos párrafos
numerados `(1) (2) (3)…`:

- **N.1** — texto jaqaru corrido (con párrafos numerados).
- **N.2** — traducción literal calcada (glosa casi morfema a morfema, unida con guiones).
- **N.3** — traducción libre al español (mismos números de párrafo).

Excepción: el texto 9 **no tiene N.3** (solo 9.1 jaqaru y 9.2 calco).

No es interlineal: las tres versiones van en bloques separados (a menudo en páginas
distintas), alineables por el número de párrafo.

Ejemplo (texto 8, párrafo 1):

- 8.1 (jaqaru): «I::"w::aqa marksanqa nuratna shunsanwa inyasa mucht'ktan-WCi.»
  (lectura real: *Iwaqa marksanqa nuratna shunsanwa inyasa mucht'ktanwa.*)
- 8.2 (calco): «NcEOtros pueblo-nuestro-en hacemos juntándones illa-a adorar-para.»
- 8.3 (libre): «Nosotros nos juntamos en nuestro pueblo para adorar la illa.»

Ejemplo (texto 10, párrafo 1):

- 10.1: «Naqa yuriutha Marmurna muyikhuma intintha 9 Juniyna. 1911.»
- 10.2: «Yo nací cerco-hechar sol-al-salir 9 de Junio en 1911.»
- 10.3: «Nací en Murmuro a la hora de echar (ganado) a la moya, al salir el sol, el 9 de
  junio de 1911.»

Además hay **notas al pie numeradas** con comentarios lingüísticos del editor, p. ej.:
«En el sufijo plural hay una diáfora» (n. 2 del texto 8), «Uksa, agua con maíz molido»
(n. 4), «Halsrutha, forma variante de la sh.» (texto 10), «El biografiado estudió hasta
el 1er. Año de Media…» (texto 11), «'Mujer agraciada'» (glosa de una palabra jaqaru del
texto 12). El OCR las intercala en medio del flujo del texto.

## Calidad OCR

El OCR es utilizable pero ruidoso. Ejemplos representativos (página impresa entre paréntesis):

1. **Cabeceras y folios mal leídos**: «ilEVISTA DEL MUSEO NACIONAL,- TOMO XXa:» → *REVISTA
   DEL MUSEO NACIONAL.- TOMO XXII* (62); folios «lS4» → *64* (64), «6G» → *66* (66),
   «xx:n» → *XXII* (68); «OJ(AWKI» / «KA WKI» / «KA WKl» → *KAWKI* (63, 65).
2. **Encabezado del informe**: «(Informc:noe: Raúl Iturrtzaga, de ¡upi)» → *(Informante:
   Raúl Iturrizaga, de Tupe)* (61); «Institulo de Estudios Etnológicos» → *Instituto* (61).
3. **Guiones de partición de línea**: «shun-/sanwa» → *shunsanwa* (61); «mucht'ktan-/WCi» →
   *mucht'ktanwa* (61); «apare-/cido» → *aparecido* (62); «comienza-/mos» (63).
4. **Misreads del español**: «Dsspués» → *Después* (65); «mÚIió» → *murió* (69); «Eolo» →
   *solo* (68); «lIevóme» → *llevóme* (69); «tomarón» → *tomaron* (70); «escogierori» →
   *escogieron* (70); «exanlina-ron» → *examinaron* (66).
5. **Puntos intrapalabra en jaqaru** (vocal «a» mal leída como punto): «tatan.nqa» →
   *tatanqa* (68); «maman.a» → *mamana* (68); «hak.kuna» → *haqkuna* (63); «k'ik.kuna» →
   *k'ikuna* (63); «uk.» → *uka* (63).
6. **Espacios que parten palabras**: «markan qa» → *markanqa* (61); «Ak nuratna may pakshi»
   con «WCi» → *wa* (61).
7. **Glotales y aspiradas**: se conservan a veces («haqe'», «ch'akpha», «much't'ktan») pero
   con ruido: «much't'ktan» (doble apóstrofe dudoso, 61); «€'n' la iglesia» → *en la iglesia*
   (69); «casó €'n'» (69).
8. **Signos basura por rayas/guiones**: «=---», «--», «:-», «'''» dispersos, p. ej.
   «aprendi:o'ndo=---est.aba» (65), «pueblo--mío--pues» (63), «cuando-estoy en-tré» (65).
9. **Notas al pie intercaladas**: las notas 1–4 del texto 8 aparecen entre 8.1 y 8.2,
   rompiendo el párrafo (61–62).
10. **Topónimos inconsistentes**: «Tupe», «Tupi», «Túpi», «¡upi», «Tupinwa», «Tupna» para
    *Tupe* a lo largo del volumen.

## Reglas post-OCR propuestas

Patrón → corrección (aplicar en este orden; las reglas 6–8 requieren revisión, no regex ciego):

1. **Cabeceras y folios**: eliminar líneas `^(REVISTA DEL MUSEO NACIONAL.*|TEXTOS DEL HAQE-ARU O KA ?WK.*|DEL HAQE-ARU O KA ?WK.*)$` y folios sueltos `^\d{1,3}:?$`.
2. **Partición de línea**: `([a-záéíóúñ'])-\s*\n\s*([a-záéíóúñ'])` → unir sin guion. Solo en secciones N.1 y N.3; en N.2 los guiones son glosas morfémicas y deben conservarse.
3. **Topónimos**: `¡upi|Tupi|Túpi|Tupna|Túpin` → `Tupe` (y variantes con sufijo: `Tupinwa` → `Tupinwa` con mayúscula consistente).
4. **Misreads frecuentes del español**: `Institulo`→`Instituto`; `Informc:noe:`→`Informante:`; `ilEVISTA`→`REVISTA`; `Dsspués`→`Después`; `Eolo `→`solo `; `mÚIió`→`murió`; `lIevóme`→`llevóme`; `tomarón`→`tomaron`; `escogierori`→`escogieron`; `exanlina`→`examiná`.
5. **KAWKI**: `OJ(AWKI|KA WKI|KA WKl|KA WKI` → `KAWKI`.
6. **Puntos intrapalabra jaqaru**: `tatan.nqa`→`tatanqa`; `maman.a`→`mamana`; `hak.kuna`→`haqkuna`; `k'ik.kuna`→`k'ikuna`; patrón general `([nkq])\.` dentro de palabra suele ser `a` elidida — aplicar con lista blanca o marcar para revisión manual contra el PDF.
7. **Espacios intrapalabra**: `(\w) (qa|wa|na|sa)\b` → unir (`markan qa`→`markanqa`) solo cuando el contexto jaqaru lo confirma; revisar contra el PDF.
8. **Apóstrofes**: `€'n'`→`en`; `'''`→`'`; verificar cada `'`/`''` (glotal/aspirada) contra la imagen del PDF antes de normalizar al alfabeto oficial.
9. **Rayas basura**: `=---|--|:-` → `-` único (en N.2) o eliminación (en N.3).
10. **Notas al pie**: reubicar líneas `^\d{1,2}\.\s` que aparecen al pie de página en un bloque «Notas» por relato, para no romper la alineación de párrafos.

## Lemas

**No hay glosarios, listas de palabras ni vocabulario en este volumen**: solo relatos con
sus tres versiones. El único material léxico son las **notas al pie** con glosas sueltas
(p. ej. «Uksa, agua con maíz molido», «Muya, pasto cercado para ganado», «'Mujer
agraciada'»). Si Farfán incluye glosario, debe estar en otro volumen de la serie (por
determinar; el vol. 2 cierra con «(Continuará)»).
