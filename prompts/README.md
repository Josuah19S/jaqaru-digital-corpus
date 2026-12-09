# prompts

Especificaciones que guían la extracción de los datasets.

- `extraction-vocabulary.md` — reglas para convertir fragmentos del *Vocabulario
  Jaqaru‑Español* (Neli Belleza) a CSV `id,jqr_raw,esp_raw,pos,entry_type`:
  prefijos glotales con `x`, subíndices por lema, `entry_type` (`lemma`/`example`),
  categoría `pos`, remisiones `V.` y notas entre `***…***`.
- `extraction-tiktok.md` — reglas de extracción de las capturas de TikTok de
  Neli Belleza (`lemma`/`example`, `confidence`, revisión pendiente).
- `normalization-vocabulary.md` — corrige la ortografía de `jqr_raw` al alfabeto oficial
  (ty→tx, tr→cx, kh→k'', ph→p'', qh→q'', …; aspiradas con `''`, glotalizadas con `'`).
- `normalization-farfan.md` — normaliza el jaqaru de los textos de Farfán (1945–1948)
  al alfabeto oficial: tabla derivada por evidencia (`h`→`j`, `e`→`i`, `o`→`u`,
  `th`→`t''`…), casos abiertos y orden de aplicación. Implementación:
  `../scripts/farfan_normalize.py`.
