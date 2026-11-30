# prompts

Especificaciones que guían la extracción de los datasets.

- `extraction-vocabulary.md` — reglas para convertir fragmentos del *Vocabulario
  Jaqaru‑Español* (Neli Belleza) a CSV `id,jqr_raw,esp_raw,pos,entry_type`:
  prefijos glotales con `x`, subíndices por lema, `entry_type` (`lemma`/`example`),
  categoría `pos`, remisiones `V.` y notas entre `***…***`.
- `normalization-vocabulary.md` — corrige la ortografía de `jqr_raw` al alfabeto oficial
  (ty→tx, tr→cx, kh→k'', ph→p'', qh→q'', …; aspiradas con `''`, glotalizadas con `'`).
