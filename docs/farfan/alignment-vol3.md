# Alineación — Farfán, Volumen 3

Salidas: `data/processed/farfan-textos/vol3.aligned.csv` (X.1↔X.3),
`vol3.gloss.csv` (X.1↔X.2), `vol3.monolingual.csv` (X.1 sin traducción libre).
Esquemas según especificación; `unit_id` = `v3-t{NN}-u{NNN}` con numeración
secuencial por relato en orden de documento de X.1.

## Método

- Cada sección X.1/X.2/X.3 se divide en **partes** (marcador impreso «N.-» al
  inicio de línea; la parte 1 es implícita) y cada parte en **unidades
  numeradas** «(N)» (la unidad 1 es implícita al inicio de parte).
- La clave de alineación es **(ordinal de parte, número de unidad)**, no el
  número impreso: el original del relato 15 imprime **dos partes «4.»** (la
  segunda debería ser 5) y ambas versiones las repiten igual, así que el
  ordinal las resuelve.
- Misreads de marcadores: `l`→1, `S`→5, `O`→0 («(l2)»=12, «(S)»=5,
  «(lO)»=10); «Ot))»→(10), «<?)»→(7), «(7}»→7. En 14.2 el OCR perdió la
  decena: «(0)» y «(1)» tras el (9) se reinterpretan como (10) y (11).
- **Regla de compatibilidad**: una parte solo se alinea si ambas versiones
  tienen el mismo número de unidades (±1). Con esto el relato 14 queda fuera
  del alineado X.1↔X.3 (ver abajo) sin regla especial por relato.
- `notes`: `doubtful-ocr` si la unidad recibió una corrección arriesgada o
  conserva residuo de OCR.

## Pares por relato

| Relato | Variedad (lang) | Pares X.1↔X.3 (aligned) | Pares glosa X.1↔X.2 | Monolingual | Unidades X.1/X.2/X.3 |
|---|---|---|---|---|---|
| 13 Autobiografía (Eloy Zanabria, Tupe) | jqr | 14 | 13 | 0 | 14 / 14 / 15 |
| 14 La Siembra de Maíz (Abad Valerio Payano, Tupe) | jqr | 0 | 12 | 12 | 12 / 12 / 6 |
| 15 Autobiografía (Lino Negrón Casas) | undetermined | 24 | 24 | 0 | 24 / 24 / 24 |
| 16 Autobiografía (Apolonio Castro) | kawki | 30 | 29 | 0 | 30 / 29 / 30 |
| 17 Autobiografía (Federico Asencio Jousi) | kawki | 12 | 12 | 0 | 12 / 12 / 12 |
| **Total** | | **80** | **90** | **12** | |

Por variedad, los 80 pares `aligned` se reparten: **jaqaru 14** (relato 13),
**undetermined 24** (relato 15), **kawki 42** (relatos 16–17). 22 pares
`aligned` llevan `doubtful-ocr`.

## Decisiones

1. **Relato 14 sin pares libres**: 14.3 condensa las 12 unidades de 14.1 en
   ~5 párrafos con numeración propia (su «(2)» corresponde al (3) de 14.1,
   etc.), así que la clave numérica produciría pares falsos. La regla de
   compatibilidad (12 vs 5-6 unidades) lo excluye: las 12 unidades de 14.1 van
   a `monolingual` y el 14.3 queda fuera del corpus paralelo. El calco 14.2 sí
   conserva la numeración de 14.1 → 12 pares de glosa correctos.
2. **Relato 13, unidad (2) perdida**: 13.1 no trae el marcador «(2)» (el
   contenido está al final de su unidad 1), así que 13.3/13.2 unidad 2 queda
   sin par y la unidad 1 de 13.1 cubre el contenido de 1–2. La parte 1 se
   alinea igual (6 vs 7 unidades, dentro de ±1).
3. **Relato 16, marcador (8)**: 16.2 no lo trae (contenido dentro del (7)):
   29 pares de glosa en vez de 30; el alineado X.1↔X.3 sí llega a 30.
4. **Guiones del calco literal (X.2)**: al unir líneas se conserva el guion
   final porque en X.2 es frontera de morfema («dos-diez-cinco»); en X.1/X.3
   el guion final se elimina (partición de palabra).
5. **Variedades** según `inventory-vol3.md`: 13–14 Tupe=jaqaru, 15 sin
   determinar (probablemente jaqaru; no se mezcla sin marcar), 16–17
   Cachuy=kawki. La columna `lang` lo refleja en cada fila.
6. **Glosarios** (`vol3.lemas-glosario.csv`): 67 filas, de las que ~63–64
   son entradas reales (14 en p. 45; 19+30 en pp. 48–49) y 3–4 son filas de
   cabecera/residuo pendientes de limpiar (ver `extraction-vol3.md`).
