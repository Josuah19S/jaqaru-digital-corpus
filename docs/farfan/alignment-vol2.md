# Alineación — Farfán, *Textos del Haqe-aru o Kawki*, Volumen 2

Produce tres CSV a partir de las unidades numeradas `(N)` de cada sección
(N.1 jaqaru, N.2 calco morfema a morfema, N.3 traducción libre):

- `data/processed/farfan-textos/vol2.aligned.csv` — pares **X.1↔X.3**
  (`unit_id,relato,lang,type,jqr_raw,esp_raw,notes`)
- `data/processed/farfan-textos/vol2.gloss.csv` — pares **X.1↔X.2**
  (`unit_id,jqr_raw,gloss_raw,notes`)
- `data/processed/farfan-textos/vol2.monolingual.csv` — unidades **X.1 sin
  par X.3** (`unit_id,relato,lang,jqr_raw,notes`)

`unit_id` = `v2-t{NN}-u{NNN}`: numeración secuencial de las unidades .1 de cada
relato, atravesando los sub-relatos en orden. `lang=jqr`, `type=sentence`,
`notes` vacío o `doubtful-ocr`.

## Pares por relato

| Relato | Título | Pares X.1↔X.3 (aligned) | Pares X.1↔X.2 (gloss) | Monolingual |
|---|---|---|---|---|
| 8 | Ch'ipi («El Pácaro») | 9 | 9 | 0 |
| 9 | «El Pueblo de Tupe» | 0 (no hay 9.3) | 4 | 4 |
| 10 | «Autobiografía» (Vega) | 14 | 14 | 0 |
| 11 | «Autobiografía» (Zanabria) | 25 | 25 | 0 |
| 12 | (título perdido; autobiografía) | 25 | 27 | 2 |
| **Total** | | **73** | **79** | **6** |

Los relatos 10 y 12 tienen **sub-relatos numerados** («2.», «3.»… al inicio de
línea) que reinician la numeración de unidades; la clave de alineación es
(relato, sub-relato, unidad):

- Relato 10: sub-1 (u1–u9), sub-2 (u1), sub-3 (u1–u4) → 14 unidades.
- Relato 12: sub-1 (u1–u5), sub-2 (u1–u11), sub-3 (u1–u3), sub-4 (u1–u3),
  sub-5 (u1), sub-6 (u1–u4) → 27 unidades.

## Tratamiento del texto 9

El texto 9 («El Pueblo de Tupe», informante Ruperto Flores C., de Tupe) **no
tiene sección 9.3 etiquetada**: solo 9.1 (jaqaru) y 9.2 (calco), ambos con 4
unidades. Consecuencias:

- Sus 4 unidades entran en **gloss** (9.1↔9.2 alinean por número sin
  problemas: (1) implícita, (2), (3), (4)).
- Al carecer de traducción libre, las mismas 4 unidades entran también en
  **monolingual** (regla «unidades .1 sin par .3»), como pide la tarea.
- Nada del texto 9 entra en aligned.

**Hallazgo documentado:** la columna derecha de la p. 63 (impresa) contiene
una traducción libre del texto 9 **sin cabecera «9.3»** (verificado en el
escaneo; el impreso pasa directamente del calco a la traducción, que ocupa la
columna derecha completa). No se usó para alinear por dos razones: (a) la tarea
y el inventario establecen que el texto 9 no tiene N.3; (b) su numeración
interna diverge de la de 9.1 (dos marcadores «(2)», lo que haría la
alineación por número poco fiable). El texto completo queda preservado en
`vol2.footnotes.txt` para una decisión futura de revisión humana.

## Decisiones

1. **Alineación por número impreso.** Cada sección se divide por sus marcadores
   `(N)` propios; el par es (relato, sub-relato, N). No se fuerza ninguna
   correspondencia semántica.
2. **Marcadores garbleados.** Heurística conservadora: el número esperado es
   anterior+1; se acepta el marcador si coincide o si coincide con su dígito
   de unidades (OCR que cae el primer dígito: «(1)» por «(11)»), marcando la
   unidad `doubtful-ocr`. Dos marcadores muy dañados se corrigen con lista
   blanca verificada: «/8)»→«(8)» (10.1) y «;O 1)»→«(11)» (12.3).
3. **Monolingual = .1 sin .3**, aunque tengan glosa (por eso el texto 9
   aparece en gloss y monolingual a la vez). Las unidades .3 sin par .1 no
   caben en ese CSV (no son jaqaru); el script las reporta por consola y no
   se detectó ninguna.
4. **Unidades .1 sin par .3 fuera del texto 9** (2 de las 6 monolingües):
   - `v2-t12-u005` (12.1 sub-1 u5 «Watchqonwa wanwaniwki shuruqa»): la
     traducción libre 12.3 sub-1 solo tiene 4 unidades.
   - `v2-t12-u019` (12.1 sub-3 u3, «Graciano Flores… barítono…»): 12.3 sub-3
     omite el marcador (3) y su contenido quedó dentro de la unidad 2.
   Ambas sí tienen glosa (están también en gloss.csv).
5. **Numeración consecutiva:** los `unit_id` son secuenciales por relato
   (v2-t08-u001…u009, v2-t10-u001…u014, v2-t11-u001…u025,
   v2-t12-u001…u027); los saltos aparentes (p.ej. t12 sin u016 en aligned)
   corresponden a unidades sin par, no a huecos de numeración.
6. **Guiones de las glosas:** en .2 los guiones son morfémicos y se conservan
   intactos, incluidos los de fin de línea (ver extraction-vol2.md §2.1).

## Verificación

Ejecutada por el propio script (asserts) y comprobada tras la ejecución:

- filas > 0 en los tres CSV (73 / 79 / 6);
- columnas exactas: 7 (aligned), 4 (gloss), 5 (monolingual), UTF-8 sin BOM;
- `unit_id` únicos dentro de cada archivo;
- 14/14 cabeceras de sección detectadas (8.1–12.3);
- numeración de unidades consecutiva por relato/sub-relato donde el OCR lo
  permite (8 casos renumerados quedan marcados `doubtful-ocr`).
