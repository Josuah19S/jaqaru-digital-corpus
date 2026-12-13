<!-- Prompt para NORMALIZAR la ortografía de los textos de Farfán (1945–1948)
     al alfabeto oficial (Resolución Directoral N° 0628-2010-ED).
     Implementación: scripts/farfan_normalize.py · Evidencia: docs/farfan/ -->

Normaliza la columna `jqr_raw` de los CSV de Farfán (`data/processed/farfan-textos/`)
al alfabeto oficial. **Solo se aplica al texto jaqaru** (columnas kawki y español
quedan raw). No traduce ni reordena: solo sustituye grafías.

### EQUIVALENCIAS (derivadas por evidencia contra Belleza/Payano)

| Farfán | Oficial | Confianza | Evidencia |
|---|---|---|---|
| `tkye` | `txi` | Alta (Santiago Chau, 13/12/2026) | sufijo limitativo; `utkye`→`utxi` |
| `tr` | `cx` | Alta (Santiago Chau, 13/12/2026) | `trunka`→`cxunka` 'diez', `qantris`→`qancxis` 'siete' (ambas en Belleza); el alfabeto oficial NO tiene `tr` |
| `ts` | `tz` | Alta (Santiago Chau, 13/12/2026) | el oficial no tiene `ts`; con lookahead `(ts)!h` para no tocar `t`+`sh` (`wantshinna`, `uktshuqa`) |
| `th` | `t''` | Alta (Santiago Chau, 13/12/2026) | confirma la decisión previa del autor; la duda de la evidencia directa (`hayllatha`→`jayllata`) queda resuelta a favor de la aspirada |
| `tch` | `tch` (sin cambio) | Alta (Santiago Chau, 13/12/2026) | `watchwa`/`washwa` se conservan tal cual |
| `h` suelta (no en `ch`/`sh`/`nh`) | `j` | Alta | `haqe`→`jaqi`, `haylla-`→`jaylla-`, `chuhchu`→`chujchu`, `Halshk-`→`jalshu` |
| `e` | `i` | Alta | oficial = 3 vocales (i/a/u); `haqe`→`jaqi` |
| `o` | `u` | Alta | `Urqo`→`urqu`, `atuqo`→`atuqu` |
| `é` | `í` | Alta | tildes sobrevivientes del OCR (`alóskámyawa`→`alúskámyawa`); el alfabeto oficial no tiene é/ó |
| `ó` | `ú` | Alta | ídem (`Ókashu`→`Úkashu`) |
| `ph` / `kh` / `qh` | `p''` / `k''` / `q''` | Media (analogía Belleza) | poca evidencia directa (`Shukipha`) |
| `chh` | `ch''` | Media (analogía Belleza) | — |
| resto (`ch`, `sh`, `'`, `ñ`, `ll`, `q`, `k`, `p`, `t`, `m`, `n`, `w`, `y`, `a`, `i`, `u`) | igual | Alta | `ch'ip`, `ñamp'an`, `marka`, `mayu`, `uta`, `aru` idénticos |

**Préstamos españoles con `tr`**: conservan `tr` (no se convierten a `cx`), igual que el
vocabulario oficial mantiene `rijistral`/`tistritu`. Excepciones actuales: `trabai`
(trabajo), `silvistri` (silvestre). Lista ampliable en `scripts/farfan_normalize.py`.

### ORDEN DE APLICACIÓN (crítico)

1. `tkye` → `txi` (antes que la regla vocálica, que si no la tapa).
2. Protección de préstamos con `tr` (placeholders) → `tr` → `cx`.
3. `ts` → `tz` con lookahead negativo `(ts)!h` (no tocar `t`+`sh`).
4. Dígrafos, el más largo primero: `chh` → `ph` → `kh` → `qh` → `th`.
5. `h` suelta → `j` con lookbehind negativo `(?<![csn])h` (NO tocar `ch`, `sh`, `nh`).
6. Vocales: `e`→`i`, `o`→`u`, `é`→`í`, `ó`→`ú`.

### CASOS ABIERTOS (se dejan tal como quedan; revisión con la lingüista)

- `ky` (fuera de `tkye`) → `txi` **revisando caso por caso** (Santiago Chau, 13/12):
  listado generado en `docs/farfan/normalizacion-ky-casos.csv` (62 palabras, dominan
  las variantes `-takye`).
- Aspiradas `ph`/`kh`/`qh`/`chh` → `p''`/`k''`/`q''`/`ch''` por analogía con Belleza —
  sin confirmación directa del lingüista todavía.
- Préstamos del español dentro del texto jaqaru heredan la adaptación vocálica
  (`señal`→`siñal`), consistente con la fonología de 3 vocales.

### CASOS CERRADOS (13/12/2026, Santiago Chau)

- `watchwa`/`washwa`: `tch` = `tch` — sin sustitución; la variación entre ambas grafías
  queda documentada para el pase humano.
- `cx` oficial: Farfán la escribe `tr` (ver equivalencias arriba).
- `th` = `t''` (aspirada) — confirma la decisión previa del autor.
- `ts` = `tz` — con excepción `t`+`sh` (lookahead).

### NOTA

Las filas marcadas `doubtful-ocr` conservan su marca: la normalización no repara
daño de OCR, solo grafías.
