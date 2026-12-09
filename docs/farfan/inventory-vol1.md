# Inventario — Farfán, *Textos del Haqe-aru o Kawki*, vol. 1

Fuente: `data/raw/farfan-textos-haqe-aru-kawki-1.pdf` → texto extraído en
`data/processed/farfan-textos/vol1.txt` (pdfminer, 15 páginas, ~46 000 caracteres).

Publicación original: J. M. B. Farfán, «Textos del Haqe-aru o Kawki»,
*Revista del Museo Nacional*, Tomo XXI, Lima, pp. 77–91. Textos recolectados en
el Distrito de Tupe (Provincia de Yauyos, Depto. de Lima) entre 1945 y 1948.
Cada página del PDF corresponde a una página del artículo (p. 1 del PDF = p. 77).

## Catálogo de relatos

| Nº | Título (según índice / cuerpo) | Páginas (art.) | Variedad |
|----|--------------------------------|---------------|----------|
| 0 | Prólogo (nota lingüística de Farfán) | 77 | — |
| 1 | La Washwa y la Zorra (en el cuerpo: «1.1.-La Zorra») | 77–79 | Tupe (jaqaru) |
| 2 | El Cóndor y el Zorro | 79–81 | Por determinar |
| 3 | El Cuye y el Zorro | 81–82 | Por determinar |
| 4 | El Cóndor y el Zorro | 82–83 | Tupe (jaqaru) |
| 5 | El Cuye y la Vieja | 83–85 | Tupe (jaqaru) |
| 6 | La Zorra y la Washwa | 85–86 | Tupe (jaqaru) |
| 7 | Autobiografía (Pablo Payano) | 86–91 | Tupe (jaqaru) |

Observaciones sobre el catálogo:

- Los relatos 1 y 6 son la misma historia (zorra, washwa y costal) contada por
  informantes distintos; los relatos 2 y 4 son dos versiones de «El Cóndor y el
  Zorro». No deben deduplicarse sin cuidado: la redacción jaqaru difiere.
- El relato 7 (Autobiografía) tiene tres subsecciones numeradas internamente
  (1. escuela/mocedad, 2. pastoreo y familia, 3. comercio de ganado), cada una
  con su traducción literal y libre. Termina con «(Continuará)»: la
  autobiografía sigue en el vol. 2.
- Incluye una canción en español («Sursalitu, sursalitu, bonito cantas…»)
  citada dos veces dentro del relato 7; el informante aclara que cantaba «en
  castellano», no en haqe-aru.

### Evidencia de la variedad (Tupe vs. Cachuy)

El prólogo (p. 77) declara: «En nuestra colección hemos recogido los dos
únicos dialectos que quedan en Tupe y en Cachuy», es decir, la colección
completa (3 volúmenes) mezcla jaqaru y kawki, pero **el vol. 1 no etiqueta la
variedad texto por texto**; solo se puede inferir por el informante:

- Relato 1: «(Informante: …de Tupe)» — el nombre se perdió en el OCR, pero
  consta «de Tupe» (p. 77).
- Relatos 2 y 3: «(Informante: Vicente Casanova)» (pp. 79, 81) — el vol. 1 no
  indica su lugar de origen. Por determinar; candidato posible a Cachuy
  (kawki), dado que el prólogo dice que se recogieron ambos dialectos y todos
  los demás informantes nombrados son del área de Tupe. Verificar en vols. 2–3
  o en la bibliografía (Hardman registra informantes de Farfán).
- Relato 4: «(Informante: Ruperta Vilca de Casas, de Tupe)» (p. 82).
- Relatos 5 y 6: «(Informante: Ruperta Vilca de Casas)» (pp. 83, 85) — la
  misma informante del relato 4, que el propio texto 4 sitúa en Tupe.
- Relato 7: «(Informante: Pablo Payano, de Aysa)» (p. 86) — Aysa es anexo del
  distrito de Tupe (la autobiografía menciona «Tupe pueblo» y Aysa como su
  base); zona jaqaru.

El prólogo añade: «Cada informante es natural y residente del lugar», lo que
refuerza que la variedad sigue al origen del informante.

## Estructura

Cada relato se presenta en **tres secciones numeradas** con el patrón
`X.1` / `X.2` / `X.3`:

- **X.1** — texto en haqe-aru, con **oraciones numeradas entre paréntesis**:
  `(1) … (2) … (3) …` (el relato 1 llega a (20); el 7 combina numeración de
  oraciones con las tres subsecciones internas).
- **X.2** — «Traducción literal»: traducción casi morfema a morfema, con
  afijos glosados con guiones, **alineada por el mismo número de oración**.
- **X.3** — «Traducción libre»: versión fluida en español, también numerada
  (la numeración no siempre coincide 1:1 con la del texto jaqaru: p. ej. el
  relato 1 tiene 20 oraciones en 1.1/1.2 pero 9 en 1.3).

No es interlineal: las tres versiones van en bloques separados, no línea a
línea. El par (X.1, X.2) es el material natural para alineación
oración-por-oración del corpus paralelo.

Ejemplos:

- Relato 1, oración (1):
  - 1.1: `(1) May atqowa puriwi may pampa-ru uk.n. tinkusptawi anthrqtra ch'ip-kuna walnaqarqaykata.`
  - 1.2: `(1) Una zorra llegó una pampa-hacia donde encontráronse muchos pájaros revoloteaban-que.`
- Relato 2, oración (2):
  - 2.1: `(2) "Hak.kiriqo: ap'skama hiwatqa palski", kuntri sawi.`
  - 2.2: `(2) Viviera-el-que día-siguiente-hasta muriese-pues comería", cóndor dice.`

Además hay **notas al pie lingüísticas** (algunas intercaladas por el OCR en
medio del texto, ver calidad OCR): p. 81 «Algunos informantes no precisan la
laríngea de la -xa velar leve y de la -qa velar sorda»; p. 83 «qa, es una
enclítica equivalente a pues…»; p. 86 «Kha - volver», «Sacar con las manos».

## Calidad OCR

La capa de texto es un OCR antiguo de una revista de 195x: el español está
muy degradado y el jaqaru aún más (apóstrofos, ñ, numeración). Ejemplos
representativos (todos de `vol1.txt`):

1. **Guiones de partición de línea dentro de palabras jaqaru**:
   `pampa-ru` (pamparu), `ch'ip-kuna` (ch'ipkuna), `k'uiyt-chu` (k'uiytchu),
   `Amuru- ' kiwa` (Amurukiwa, con apóstrofo huérfano), `atu-qo` (atuqo).
2. **ñ leída como `n.` o `n.n`**: `yan.n.a`, `nunkun.n.a`, `uk.n.`
   (ukña), `Se:cóón Lingüística` (Sección), `trascri.pción`,
   `fonemiza-c'.ón` (fonemización).
3. **Misreads en español**: `naciBron` (nacieron), `mUChO[3` (muchos),
   `encontrárons3` (encontráronse), `qusdó` (quedó), `bebar` (beber),
   `aauardis nte` (aguardiente), `apreridía` (aprendía), `Daspués`/`Luepo`
   (Después/Luego), `1bq` (Iba), `IDee` (lame), `cast311anc` (castellano).
4. **Signos glotales/aspirados mal leídos**: apóstrofos huérfanos a fin de
   línea (`ch'ip- '`, `llamó ' '.`), `ch'pkuna` (ch'ipkuna, vocal caída),
   `waruq'o` vs `warua'o` (inconsistente), `watchwa` vs `washwa` (confusión
   t/s en la misma palabra), `q'oqnuqowata`.
5. **Numeración de oraciones ilegible**: `(W)` = (9), `(-l6)` = (16),
   `OS)` = (15), `(lO)` = (10), `(IS)` = (15), `(l)` = (11) según secuencia.
6. **Cabeceras corrompidas**: `TEXTOS DEL HAQE-ARU O KAWAY` (KAWKI),
   `HAQE:ARUO`, `Ka wki`, `Haq e-aru`, `kawkL` (kawki), `crcara` (cacara).
7. **Intercalado de columnas** (la revista es a dos columnas y pdfminer no
   siempre respeta el orden): en p. 86 el título «7.1.-Autobiografía» aparece
   *después* de un fragmento de su propio texto y de la canción «Sursalitu»;
   las notas al pie quedan embebidas en medio de la prosa.
8. **Encabezados de sección dañados**: `1.2.-Traducción IHeral` (literal),
   `2. S.-Traducción Libre` (2.3), `S . l.-El Cuye` (3.1), `5 . 1 _ -`,
   `7.2.- Tra ducción iiterai`.

## Reglas post-OCR propuestas

Correcciones mecánicas (a aplicar con conciencia de sección: X.1 es texto
jaqaru; X.2 usa guiones legítimos de glosa morfema a morfema y NO deben
unirse):

1. `(\w)-\s*\n\s*\w` en secciones X.1 → unir sin guion: `pampa-ru`→`pamparu`,
   `ch'ip-kuna`→`ch'ipkuna`, `k'uiyt-chu`→`k'uiytchu`. **No aplicar** en X.2
   (glosas) ni en X.3 (español con guion de silabeo legítimo, revisar con
   diccionario).
2. `n.n` / `n.` dentro de palabra jaqaru → `ñ`: `yan.n.a`→`yañña`,
   `nunkun.n.a`→`nunkunña`, `uk.n.`→`ukña`. Generar lista de revisión manual.
3. Apóstrofo huérfano a fin de línea (`ch'ip- '`, `Amuru- '`) → eliminar el
   apóstrofo suelto y unir: `ch'ip-`, `Amuru-`.
4. Eliminar cabeceras/pies repetidos: `REVISTA DEL MUSEO NACIONAL.-TOMO XXI`,
   `TEXTOS DEL HAQE-ARU O KAW(K)I/Y`, números de página sueltos (77–91),
   `(Continuará)` (conservar una sola vez como marca de continuación).
5. Numeración de oraciones: `(W)`→`(9)`, `(-l6)`→`(16)`, `OS)`→`(15)`,
   `(lO)`→`(10)`, `(IS)`→`(15)`, `(l)`→`(11)` — solo cuando la secuencia
   (n−1, n+1) lo confirma.
6. Misreads frecuentes del español (X.2/X.3): `naciBron`→nacieron,
   `[3`/`s3`→se, `S-9`→se, `qusdó`→quedó, `bebar`→beber, `puas`→pues,
   `waE.hwa`→washwa, `Daspués`→Después, `Luepo`→Luego, `1bq`→Iba, `vso`→veo,
   `IDee`→lame, `com3r`→comer, `cast311anc`→castellano,
   `aauardis nte`→aguardiente, `apreridía`→aprendía.
7. `watchwa`→`washwa` (confusión t/s del OCR) — unificar, pero verificar antes
   si Farfán mismo alterna ambas grafías en el original impreso.
8. Encabezados de sección: normalizar `X. l`/`X. l.-`/`S . l`→`X.1`,
   `2. S`→`2.3`, `IHeral`/`iiterai`→`literal`, `Trad.ucción`→`Traducción`.
9. Reordenar manualmente la página 86 (relato 7): el intercalado de columnas
   deja el título y el inicio de la autobiografía fuera de lugar; no es
   corregible con regex.
10. Las notas al pie (lingüísticas) deben separarse del cuerpo y guardarse
    aparte (son metadatos del editor, no texto del relato).

## Lemas

El vol. 1 **no contiene glosarios ni listas de vocabulario**: es solo relatos
con sus traducciones. Material léxico-gramatical incidental:

- Prólogo (p. 77–78): descripción fonológica del haqe-aru (inventario de
  aspiradas `ph, th, chh, sh, kh, qh`, glotalizadas `p', t', ch', k', q'`,
  retroflejas, y una lista de racimos consonánticos) — útil como referencia
  de la ortografía usada por Farfán, no como fuente de lemas.
- Notas al pie dispersas con glosas gramaticales: `qa` (enclítica ≈ «pues» /
  a veces acusativo), `kha` = volver, «sacar con las manos», variación
  `-xa`/`-qa` entre informantes.

La extracción de lemas, si la hay, debería buscarse en los vols. 2–3.
