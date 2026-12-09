# Extracción — Payano, *Tesoro de nombres jaqaru*, glosario

Fuente: `data/raw/payano-tesoro-nombres-jaqaru/glosario.pdf` →
`data/processed/payano-tesoro/glosario.csv` (pdfminer.six, 8 páginas, 209 entradas).

Script: `scripts/payano_tesoro_glosario.py`
(`python -I scripts/payano_tesoro_glosario.py`, rutas relativas a la raíz del repo).
Sustituye a `scripts/extract_glosary_tesoro.py` (que usaba pdfplumber, no instalado
en el entorno, y producía `data/processed/glosary-tesoro.csv`).

## Qué contiene el glosario

«Glosario de términos de uso frecuente en una Oficina de Registro del Estado
Civil» (título jaqaru: *Istatu Siwil Rijistr Utat" apsap"apsap" Arkun akratsa –
qillqkatsa*), bilingüe castellano–jaqaru, con 209 entradas numeradas (1–209) sobre
terminología de registro civil (actas, inscripciones, RENIEC, solicitudes,
notificaciones). Es un glosario de frases y términos, no un diccionario: cada
entrada es un término castellano con su equivalente jaqaru.

**Nombres propios / onomástica:** sí los hay y se incluyen como lemas válidos
(p. ej. *Tupe* = *Marka*, *Yauyos* = *Yawyu*, *República del Perú* = *Piru Marka*,
*JIQ* = *CUI*). Al ser entradas numeradas del glosario, se extraen igual que el
resto.

## Ortografía de la fuente

La fuente **ya usa el alfabeto oficial** (Resolución Directoral N° 0628-2010-ED):
aparecen `tx` (*Atxarshut*), `cx` (*Ancxacx*), `tz` (*Patza*, *Ajtz*), `nh`
(*akanh*), `sh`, `ch`, `ll`, `k'`, `p'`, `q'`, `t'`. **No** usa las convenciones
pre-oficiales del Vocabulario de Belleza (`ty`, `tr`, `kh`, `ph`, `qh`, `th`,
`tsh`), por lo que **las equivalencias de `scripts/normalize_vocab_csv.py` no se
aplican**: hacerlo corrompería préstamos del castellano como *Tramitnushu*
(trámite) o *Tistiku* (testigo).

Única convención no oficial detectada: la **comilla doble `"` (U+0022) como
abreviatura tipográfica de la aspirada `''`**, mientras que la glotalizada `'`
se escribe ya con el apóstrofo oficial (p. ej. *qillqt'ata*, *Illt'iyishnushptak*).
Evidencia del valor `"` = `''` por correspondencia con el Vocabulario de Belleza:

| Payano (crudo) | Belleza | Significado |
|---|---|---|
| `apsap"apsap"` | `apsap'' apsap''a` | todos los días |
| `Kikip"` | `kikip''wa` | es parecido |
| `Ukp"a` | `p''ukp''ukta` | total |

Regla de normalización aplicada (única): `"` → `''` en `jqr`; `jqr_raw` queda
intacto. 93 de 209 entradas cambiaron. Caveat: algún caso aislado como
*illt"apisna* (→ *illt''apisna*; Belleza trae *illt'ata* «conocido») se normaliza
por la regla general; conviene validar el paradigma aspirado/glotalizado con la
lingüista, igual que el bloque (B) de Belleza.

Las secuencias `ts` restantes (*Tinhqkatskama*, *juchantzk*) son `t`+`s` en
frontera de morfema o préstamo, no la africada pre-oficial (que la fuente ya
escribe `tz`); se conservan tal cual, en paralelo a la excepción `tsh` documentada
en `prompts/normalization-vocabulary.md`.

## Reglas de extracción

- Tabla sin bordes: columnas separadas por posición horizontal (ordinal+castellano
  en x < 75 pt, continuación del castellano en 75–205, jaqaru en x ≥ 205). Algunos
  renglones funden castellano y jaqaru en un solo objeto de pdfminer (12 casos);
  el reparto se hace carácter a carácter según su coordenada x.
- Un renglón izquierdo que abre con ordinal inicia una entrada; los demás
  prolongan la entrada abierta (también entre páginas).
- Se descartan los pies de página numéricos (foliación del folleto: 46, 81–88,
  52–53) y las cabeceras/títulos de la página 1.
- `id`: `pt-001`…`pt-209`, secuencial en orden de aparición (no usa el ordinal de
  la fuente; ver errata abajo). `source`: `payano-tesoro`.
- `pos`: **vacío en todas las filas** — la fuente no indica categoría
  gramatical y no se inventa.
- Entradas con celda vacía: 0 descartadas (las 209 tienen jqr y esp).

**Errata de la fuente:** el ordinal 178 aparece repetido como «175» (la entrada
«Se ha presentado el/la ciudadana»); la numeración del PDF salta de 177 a 175 y
sigue en 179. Los ids secuenciales del CSV no dependen del ordinal, así que no
afecta al dataset.

## Conteo y diferencias contra el CSV viejo

| | `glosary-tesoro.csv` (viejo) | `payano-tesoro/glosario.csv` (nuevo) |
|---|---|---|
| Filas | 209 | 209 |
| Columnas | `jqr,esp` | `id,source,jqr_raw,jqr,esp,pos` |
| Ortografía jaqaru | cruda (conserva `"`) | `jqr_raw` cruda + `jqr` normalizada (`"` → `''`) |
| `pos` | (no existe) | vacío |
| Origen | pdfplumber (no instalado) | pdfminer.six, reprocesado del raw |

El conteo coincide (209 = 209) y el contenido también: las 209 glosas
castellanas y los 209 textos jaqaru crudos son idénticos a los del CSV viejo
(comparación 1 a 1, 0 diferencias). Las únicas diferencias son de esquema: ids
únicos `pt-*`, columna `source`, columna `jqr` normalizada al alfabeto oficial
y `pos` vacío. El CSV nuevo es el que debe alimentar `data/final/jaqaru-vocabulary.csv`.
