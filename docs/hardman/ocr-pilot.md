# Piloto OCR — Hardman (fase 2): Tesseract vs EasyOCR

**Fecha:** 2026-12-13 · **Decisión:** Tesseract (`que` para jaqaru; `que+spa` para páginas con español). EasyOCR descartado.

## Contexto

`data/raw/hardman-atqu-sawdill-palki.pdf` (32 páginas, escaneado, 0 caracteres extraíbles).
Fase 2 del corpus: OCR completo. Los motores candidatos se compararon sobre 3 páginas
gold antes de comprometer el pipeline completo.

**Corrección importante:** `aym.traineddata` NO existe en los repos oficiales de
Tesseract (tessdata, tessdata_fast y tessdata_best devuelven 404; el archivo instalado
en `C:\Program Files\Tesseract-OCR\tessdata\` era una página HTML 404 guardada como
`.traineddata`). El proxy disponible más cercano es **`que` (quechua)**: alfabeto con
eyectivas escritas con apóstrofo (`p'`, `t'`, `k'`, `ch'`) y sistema vocálico a/i/u —
el patrón de caracteres que el jaqaru de Hardman necesita (aspiradas con apóstrofo,
glotalizadas con dígrafo en `x`: `kx`, `tx`, `chx`…).

## Método

- Páginas extraídas del PDF a `data/raw/hardman-scan/page-NN.jpg` (32 imágenes únicas;
  los recursos del PDF están compartidos, deduplicadas por hash).
- **Gold:** 3 páginas de tipos distintos, transcritas visualmente con ayuda del OCR
  (andamio): `p09` (texto jaqaru completo), `p24` (español completo), `p21` (bilingüe
  interlineal). En `data/processed/hardman/ocr-pilot/gold/`.
- Motores: Tesseract 5.4 (`que`, `spa`, `que+spa`, PSM 3) y EasyOCR (`['es','en']`, CPU).
- CER = distancia de Levenshtein sobre texto normalizado en espacios. Script:
  `scripts/hardman_ocr_pilot.py`.

## Resultados

| Página | Motor | CER | Apóstrofos (gold) |
|---|---|---:|---|
| p09 (jaqaru, 875 chars) | tes `que` | **1,71 %** | 8 / 11 |
| | tes `spa` | 4,00 % | 6 / 11 |
| | tes `que+spa` | 3,09 % | 6 / 11 |
| | EasyOCR | 5,94 % | **0 / 11** |
| p24 (español, 953 chars) | tes `que` | 6,72 % | — |
| | tes `spa` | 4,93 % | — |
| | tes `que+spa` | **3,78 %** | — |
| | EasyOCR | 8,71 % | — |
| p21 (bilingüe, 564 chars) | tes `que` | **4,79 %** | 12 / 12 |
| | tes `spa` | 7,62 % | 13 / 12 |
| | tes `que+spa` | 7,45 % | 13 / 12 |
| | EasyOCR | 12,06 % | 12 / 12 |

## Decisión y justificación

1. **EasyOCR descartado** por dos razones independientes:
   - **0 apóstrofos en la página jaqaru** (p09): no representa la serie
     aspirada/glotalizada — fatal para el jaqaru, el rasgo que más distingue la lengua.
   - Peor CER en las 3 páginas, incluida la española (8,71 % vs 3,78 %).
   - Además: su inferencia torch en CPU satura todos los núcleos de forma sostenida
     (coincidió con reinicios abruptos de la laptop — Event ID 41, BugcheckCode 0).
2. **Tesseract con `que`** para páginas jaqaru: mejor CER y mejor recuperación de
   apóstrofos (8/11 y 12/12). **`que+spa`** para páginas con español (mejor CER en p24).
3. La compuerta de calidad sigue siendo el **post-OCR por reglas + pase humano**
   (A04, Agarwal & Anastasopoulos, 2024: la corrección post-OCR reduce errores 2–5×,
   más que la elección del motor). Los casos dudosos se marcan `doubtful-ocr`, como
   en Farfán.

## Limitaciones del piloto

- **Sesgo del gold:** la transcripción usó el OCR como andamio, lo que favorece a
  Tesseract en CER. La señal decisiva (apóstrofos) es menos circular: EasyOCR
  produce 0 donde el gold tiene 11.
- Un solo PSM (3) probado; sin tuning de Tesseract.
- Fallback si `que` no sostiene la calidad apóstrofo a escala: **VLM como OCR**
  (A33, Chung & Choi, 2026), ya anotado en el plan para Hardman.

## Notas operativas

- Traineddata válidos en `temp/tessdata/` (gitignored): `que`, `spa`, `eng`, `osd`
  descargados de `tesseract-ocr/tessdata_fast`. Los `aym`/`spa` de
  `C:\Program Files\Tesseract-OCR\tessdata\` son HTML 404 (descarga rota) —
  reemplazar o usar `TESSDATA_PREFIX` al dir local.
- Evitar EasyOCR en esta laptop (carga CPU sostenida; 3 apagados inesperados
  registrados el día del piloto).
