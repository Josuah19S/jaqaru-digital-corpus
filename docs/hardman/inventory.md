# Inventario — Atqu Sawdill Palki (M. J. Hardman)

**Fuente:** `data/raw/hardman-atqu-sawdill-palki.pdf` (32 páginas escaneadas, sin capa de texto).
**Páginas extraídas:** `data/raw/hardman-scan/page-NN.jpg` (dedup por hash; los recursos del PDF están compartidos entre páginas).
**OCR:** Tesseract 5.4, `que` (piloto en `ocr-pilot.md`). Salidas: `data/processed/hardman-textos/ocr/`.

El libro presenta el cuento «Atqu Sawdill Palki» (Zorro come sandía) en tres formatos,
más un vocabulario del cuento. **Ortografía con convención de apóstrofos, cercana a la
oficial** (verificado contra el vocabulario de Belleza: `kutxi` ‘vez’, `punk` ‘puerta’
y `aruma` ‘noche’ coinciden exactas; la serie glotalizada `'` —`t'`, `tz'`, `p'`— y
aspirada `''`/`"` aparecen en el texto). Vocales a/i/u. *(Corrección 13/12: la primera
versión de este inventario asumía el sistema x-dígrafo `kx`/`chx` de los prefijos de ID
del vocabulario; el texto del libro NO lo usa.)*

| Páginas | Tipo | Contenido |
|---|---|---|
| p01 | Portada | Título bilingüe + precio |
| p02–p04 | Blancas/ilustraciones | Sin texto |
| p05 | Portada interior | Título + créditos (qillqaq, ilustradora, impresión) |
| p06–p08 | **Vocabulario jaqaru→español** | `ak'ama así`, `aka este, aquí`, … (~15 líneas/pág) |
| p09–p11 | **Texto jaqaru completo** | El cuento en jaqaru corrido (pág. 6–8 del libro) |
| p12–p14 | **Vocabulario español→jaqaru** | `abajo manha`, `gente jaqi`, … (orden invertido) |
| p15 | Inicio interlineal | Título bilingüe + primeras líneas jaqaru |
| p16 | Ilustración | Solo número de página (12) |
| p17–p23 | **Versión interlineal bilingüe** | Línea jaqaru + glosa española alternadas (pág. 13–19) |
| p24–p26 | **Texto español completo** | El cuento en español corrido (pág. 20–22) |
| p27–p29 | Texto jaqaru (duplicado) | Mismo cuento de p09–p11, segundo escaneo — NO se extrae (reservado para cross-check) |
| p25, p30, p31, p32 | Ilustraciones/blancas | p31–p32 son imágenes grandes (contraportada) |

## Decisiones

- **Fuente de pares paralelos:** la versión interlineal (p15, p17–p23) — alineación
  línea a línea directa. El texto corrido jaqaru (p09–p11) va a monolingual; el español
  corrido (p24–p26) queda como referencia (los pares ya vienen del interlineal).
- **p27–p29 no se extraen:** es el mismo texto que p09–p11 (otro escaneo); se anota
  como material de cross-check de OCR si hace falta.
- **Ortografía Hardman preservada** en `data/processed/hardman-textos/` (como el kawki
  de Farfán queda RAW): la normalización al alfabeto oficial (`kx`→`k'`, `'`→`''`) es un
  paso aparte con especificación propia (`prompts/normalization-hardman.md`, pendiente).
- **Vocabulario (p06–p08, p12–p14):** split best-effort jaqaru/español por línea;
  dudoso marcado. El pase humano con la lingüista resuelve.
- Todo sale con `reviewed=false` (compuerta = pase humano, como en Farfán).
