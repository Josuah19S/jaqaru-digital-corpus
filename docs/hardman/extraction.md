# Extracción — Atqu Sawdill Palki (Hardman, fase 2, primera pasada)

**Fecha:** 2026-12-13 · **Script:** `scripts/hardman_extract.py` · **OCR:** piloto en `ocr-pilot.md`.

## Salidas (todas con `reviewed=false`; compuerta = pase humano)

| Archivo | Filas | Contenido |
|---|---:|---|
| `data/processed/hardman-textos/aligned.csv` | 37 | Pares interlineales jqr↔esp (p15, p17–p23) |
| `data/processed/hardman-textos/monolingual.csv` | 26 | Párrafos del texto jaqaru corrido (p09–p11) |
| `data/processed/hardman-textos/glosario.csv` | 150 | Vocabulario del cuento (p06–p08 jqr→esp; p12–p14 esp→jqr) |

Esquemas: `aligned = id,page,jqr_raw,jqr,esp_raw,esp,reviewed` ·
`monolingual = id,page,jqr_raw,jqr,reviewed` ·
`glosario = id,page,raw,jqr,esp,doubtful,reviewed`.

## Método

- **Merge por lado:** los pares se clasifican sobre el OCR `que+spa` (español con
  acentos correctos) y el lado jaqaru se toma del OCR `que` (mejor apóstrofos) cuando
  ambas configs producen el mismo número de pares en la página — ocurrió en las 8
  páginas interlineales (sin fallback).
- **Clasificación de líneas** (interlineal): español si ≥2 palabras funcionales
  (lookup con acentos normalizados) y sin x-dígrafo; jaqaru si lleva apóstrofo o
  x-dígrafo o palabra jaqaru conocida; el resto se descarta como artefacto y se cuenta.
- **Limpieza conservadora** (`clean_jqr`): mojibake inequívoco de apóstrofo
  (`”’‘"` → `'`) y `!` entre letras → `'` (p. ej. `tz'!iq` → `tz''iq`). Nada más.
  El lado español solo elimina comillas curvas (el diálogo usa `< >`).
- **Glosario:** split best-effort — jqr→esp por primer token (2 si el segundo también
  parece jaqaru, p. ej. `apsap apsap"`); esp→jqr por primer token con apóstrofo/x-dígrafo
  (p. ej. `cabeza namp' a`). Sin señal (`abajo manha`) → `doubtful=yes`: 70/150.

## Pendiente de revisión humana (con la lingüista)

- 2 pares con e/o en el lado jaqaru (hp21-u028, hp21-u029: `najcex'!iwi`…): Hardman no
  usa e/o — ruido de OCR o palabra mal leída.
- 70 líneas del glosario sin split confiable (mayoría esp→jqr sin apóstrofo).
- La correspondencia `"` en el OCR (p. ej. `k'"uwa`) se mapea a `'` en `jqr`; confirmar
  con el original si es aspirada simple (`k'uwa`, ortografía Hardman).
- p27–p29 (texto jaqaru duplicado) no se extraen: reservado para cross-check de OCR.

## Normalización al alfabeto oficial: casi identidad

*(Corrección 13/12: el libro usa convención de apóstrofos cercana a la oficial —
`atzt'a`, `tz'iq`, `apsap apsap"` — NO el sistema x-dígrafo `kx`/`chx` que se asumió
primero; verificado contra el vocabulario de Belleza.)* `data/processed/hardman-textos/`
preserva el texto tal cual (como el kawki de Farfán queda RAW). La normalización
pendiente es mayormente **reparación de OCR** (apóstrofos caídos, `"` → ¿`''`?, e/o
anómalas), no un mapeo de grafías como el de Farfán. Especificación propia
(`prompts/normalization-hardman.md`, pendiente) y se aplica en el ensamblador.
