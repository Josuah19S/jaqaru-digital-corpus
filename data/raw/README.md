# data/raw

Fuentes originales (**no editar**). Material de entrada del corpus; las salidas
regenerables viven en `../processed/` y `../final/`.

**Convención de nombres:** `apellidoautor-titulo.pdf` en minúsculas, sin tildes ni
espacios (guiones). Cuando un PDF se divide en fragmentos, estos van en una carpeta
homónima `apellidoautor-titulo/`.

## PDFs de origen

| Archivo | Autor / entidad | Obra | Uso |
|---|---|---|---|
| `belleza-vocabulario-jaqaru.pdf` | Neli Belleza Castro | *Vocabulario Jaqaru–Español* | **Fuente léxica principal** (entrada del pipeline) |
| `eslinger-jaqaru-en-el-tiempo.pdf` | Eslinger | *Jaqaru en el tiempo* | Consulta lingüística |
| `farfan-textos-haqe-aru-kawki-1.pdf` (y vols. 2–3) | José María Benigno Farfán | *Textos del Haqe-aru o Kawki* (*Revista del Museo Nacional*, t. XXI–XXIII; Valcárcel solo editó la revista) | Relatos paralelos de Tupe (jaqaru) y Cachuy (kawki): cada texto trae original (X.1), traducción literal (X.2) y traducción libre (X.3) |
| `hardman-atqu-sawdill-palki.pdf` | M. J. Hardman | *Atqu sawdill palki* | Escaneado sin capa de texto; requiere OCR completo (fase 2) |
| `mincul-enciclopedia-lenguas.pdf` | Ministerio de Cultura | Enciclopedia de lenguas (sección jaqaru) | Alfabeto oficial (39 grafemas, RD 0628-2010-ED) |
| `minedu-atximkuna-historias-relatos.pdf` | MINEDU | *Atximkuna: historias y relatos* | Textos y relatos |
| `monografia-jaqaru.pdf` | (no indicado en el nombre) | Monografía del jaqaru | Consulta |
| `payano-jaqarus-quillqt-yatxnushstaki.pdf` | Payano | *Jaqarus quillqt yatxnushstaki* | Textos |
| `payano-tesoro-nombres-jaqaru.pdf` | Payano | *Tesoro de nombres jaqaru* | Onomástica |

## Fragmentos y derivados

- `belleza-vocabulario-jaqaru/p<ini>-<fin>.pdf` — 10 fragmentos de páginas del
  vocabulario (entrada del pipeline): `p011-021`, `p022-040`, `p041-050`,
  `p051-062`, `p063-071`, `p072-085`, `p086-093`, `p094-103`, `p104-114`, `p115-129`.
- `payano-tesoro-nombres-jaqaru/glosario.pdf` — glosario extraído del *Tesoro de
  nombres jaqaru* (entrada de `scripts/extract_glosary_tesoro.py`; reprocesado con
  esquema nuevo por `scripts/payano_tesoro_glosario.py`).

## Capturas de video

- `belleza-tiktok/TT-<nnn>-<AAAAMMDD>.png` — 53 capturas de la cuenta de TikTok de
  la lingüista Neli Belleza (2024–2026), para transcripción (OCR + revisión) con
  `scripts/ocr_processor.py`.

## Salidas

Las salidas se generan en `../processed/` y `../final/`.
