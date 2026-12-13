# Curación de los textos de Hardman (fase 2) con evidencia del vocabulario de
# referencia: *Vocabulario Jaqaru-Español* de Neli Belleza (1993) — obra de la
# lingüista y hablante nativa que sirve de base del proyecto (el alfabeto oficial
# es la RD 0628-2010-ED, pero el léxico de referencia es de Belleza).
# Reglas derivadas el 13/12/2026 cruzando contra Belleza (docs/hardman/extraction.md):
#  - '"' -> '' (aspirada): apsap''apsap'', k''uwa, ak''ama, uk''ama, ukat''a, aykap''a
#  - series de 3+ apóstrofos -> '' (el alfabeto oficial no tiene más de dos)
#  - '!' entre letras -> ' (apóstrofo OCR)
#  - najcex/najoex/najox'/najex' -> najcx' (oficial najcx'i 'patear')
#  - ak'ama -> ak''ama (oficial ak''ama 'así'; el propio libro trae ak"ama en p12)
#  - glosario: rescate de splits dudosos contra el vocabulario y el glosario cruzado
# Marca doubtful_ocr lo que necesita ojos humanos; reviewed sigue siendo false.
import csv, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / 'data' / 'processed' / 'hardman-textos'

def leer(ruta):
  with open(ruta, encoding='utf-8-sig', newline='') as f:
    return list(csv.DictReader(f))

def escribir(ruta, campos, filas):
  with open(ruta, 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=campos, quoting=csv.QUOTE_ALL, lineterminator='\n')
    w.writeheader()
    w.writerows(filas)

def clean_jqr(s):
  t = s.replace('”', "'").replace('’', "'").replace('‘', "'")
  t = t.replace('"', "''")               # aspirada (evidencia: apsap'', k''uwa, ukat''a)
  t = re.sub(r"(?<=[\w'])!(?=[\w'])", "'", t)  # '!' entre letra/apostrofo = apóstrofo OCR
  t = re.sub(r"'{3,}", "''", t)           # el oficial no tiene series de 3+
  # e/o de OCR con evidencia oficial (najcx'i 'patear'; el oficial no tiene e/o)
  t = re.sub(r"\bnajcex", "najcx", t)
  t = re.sub(r"\bnajoex", "najcx", t)
  t = re.sub(r"\bnajox'", "najcx'", t)
  t = re.sub(r"\bnajex'", "najcx'", t)
  t = re.sub(r"\bak'ama\b", "ak''ama", t)  # oficial ak''ama 'así'
  # apóstrofo rendido como '!' + espacio espurio (evidencia oficial: tz'iqa, namp'a)
  t = re.sub(r"tz!\s+iq", "tz'iq", t)
  t = re.sub(r"Namp!\s+ansk", "Namp'ansk", t)
  t = re.sub(r"namp!\s+ansk", "namp'ansk", t)
  return t

def es_dudoso(raw, curado):
  # marcas de OCR que requieren revisión humana
  return "yes" if re.search(r"[!\"]", raw) or "najcx" in curado and "najcx" not in raw.lower() else "no"

def curar_pares():
  for nombre, campos in [("aligned", ["id", "page", "jqr_raw", "jqr", "esp_raw", "esp", "reviewed", "doubtful_ocr"]),
                         ("monolingual", ["id", "page", "jqr_raw", "jqr", "reviewed", "doubtful_ocr"])]:
    filas = leer(DIR / f"{nombre}.csv")
    for r in filas:
      r["jqr"] = clean_jqr(r["jqr_raw"])
      r["doubtful_ocr"] = es_dudoso(r["jqr_raw"], r["jqr"])
    escribir(DIR / f"{nombre}.csv", campos, filas)
    nd = sum(1 for r in filas if r["doubtful_ocr"] == "yes")
    print(f"{nombre}: {len(filas)} filas, {nd} doubtful_ocr")

def curar_glosario():
  # vocabulario de referencia (Belleza 1993) + headwords confiables del propio libro
  oficiales = {r["jqr"].strip().lower() for r in leer(ROOT / 'data' / 'final' / 'jaqaru-vocabulary.csv')}
  filas = leer(DIR / "glosario.csv")
  confiables = {r["jqr"].strip().lower() for r in filas
                if r["doubtful"] == "no" and r["page"] in ("06", "07", "08")}
  rescatadas = 0
  for r in filas:
    r["jqr"] = clean_jqr(r["jqr"])
    if r["doubtful"] == "no":
      # token partido por el OCR: si unir los dos últimos tokens da una palabra del
      # vocabulario, se une (namp' a -> namp'a)
      toks = r["jqr"].split()
      if len(toks) >= 2 and r["jqr"].lower() not in oficiales:
        unido = " ".join(toks[:-2] + [toks[-2] + toks[-1]])
        if unido.lower() in oficiales:
          r["jqr"] = unido
      continue
    # dudoso: reintentar el split validando contra Belleza (1993) y el propio libro
    toks = r["raw"].split()
    jqr_first = r["page"] in ("06", "07", "08")
    candidatos = []
    if jqr_first:
      candidatos = [(" ".join(toks[:1]), " ".join(toks[1:]))]
      if len(toks) > 2:
        candidatos.append((" ".join(toks[:2]), " ".join(toks[2:])))
    else:
      candidatos = [(" ".join(toks[i:]), " ".join(toks[:i])) for i in range(1, len(toks))]
    hit = next((c for c in candidatos
                if c[0].strip().lower() in oficiales | confiables), None)
    if hit:
      r["jqr"], r["esp"] = clean_jqr(hit[0]), hit[1]
      r["doubtful"] = "no"
      rescatadas += 1
  escribir(DIR / "glosario.csv",
           ["id", "page", "raw", "jqr", "esp", "doubtful", "reviewed"], filas)
  nd = sum(1 for r in filas if r["doubtful"] == "yes")
  print(f"glosario: {len(filas)} filas, {rescatadas} rescatadas por evidencia, {nd} siguen dudosas")

if __name__ == "__main__":
  curar_pares()
  curar_glosario()
