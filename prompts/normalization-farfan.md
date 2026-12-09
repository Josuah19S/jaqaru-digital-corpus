<!-- Prompt para NORMALIZAR la ortografía de los textos de Farfán (1945–1948)
     al alfabeto oficial (Resolución Directoral N° 0628-2010-ED).
     Implementación: scripts/farfan_normalize.py · Evidencia: docs/farfan/ -->

Normaliza la columna `jqr_raw` de los CSV de Farfán (`data/processed/farfan-textos/`)
al alfabeto oficial. **Solo se aplica al texto jaqaru** (columnas kawki y español
quedan raw). No traduce ni reordena: solo sustituye grafías.

### EQUIVALENCIAS (derivadas por evidencia contra Belleza/Payano)

| Farfán | Oficial | Confianza | Evidencia |
|---|---|---|---|
| `h` suelta (no en `ch`/`sh`/`nh`) | `j` | Alta | `haqe`→`jaqi`, `haylla-`→`jaylla-`, `chuhchu`→`chujchu`, `Halshk-`→`jalshu` |
| `e` | `i` | Alta | oficial = 3 vocales (i/a/u); `haqe`→`jaqi` |
| `o` | `u` | Alta | `Urqo`→`urqu`, `atuqo`→`atuqu` |
| `é` | `í` | Alta | tildes sobrevivientes del OCR (`alóskámyawa`→`alúskámyawa`); el alfabeto oficial no tiene é/ó |
| `ó` | `ú` | Alta | ídem (`Ókashu`→`Úkashu`) |
| `th` | `t''` | Decisión del autor | regla de Belleza por analogía; ⚠️ la evidencia directa (`hayllatha`→`jayllata`) apunta a `t` — pendiente de validar con la lingüista |
| `ph` / `kh` / `qh` | `p''` / `k''` / `q''` | Media (analogía Belleza) | poca evidencia directa (`Shukipha`) |
| `chh` | `ch''` | Media (analogía Belleza) | — |
| resto (`ch`, `sh`, `'`, `ñ`, `ll`, `q`, `k`, `p`, `t`, `m`, `n`, `w`, `y`, `a`, `i`, `u`) | igual | Alta | `ch'ip`, `ñamp'an`, `marka`, `mayu`, `uta`, `aru` idénticos |

### ORDEN DE APLICACIÓN (crítico)

1. Dígrafos, el más largo primero: `chh` → `ph` → `kh` → `qh` → `th`.
2. `h` suelta → `j` con lookbehind negativo `(?<![csn])h` (NO tocar `ch`, `sh`, `nh`).
3. Vocales: `e`→`i`, `o`→`u`, `é`→`í`, `ó`→`ú`.

### CASOS ABIERTOS (se dejan tal como quedan; revisión con la lingüista)

- `watchwa`/`washwa` → ¿`watxwa`? (¿`tch`→`tx`?) — el propio Farfán alterna ambas grafías.
- Sufijo `-tkye` / `ky` (`utkye`) — sin resolución.
- Cómo transcribe Farfán las oficiales `cx` y `tz` — no aparece claro en los textos.
- Préstamos del español dentro del texto jaqaru heredan la adaptación vocálica
  (`señal`→`siñal`), consistente con la fonología de 3 vocales.

### NOTA

Las filas marcadas `doubtful-ocr` conservan su marca: la normalización no repara
daño de OCR, solo grafías.
