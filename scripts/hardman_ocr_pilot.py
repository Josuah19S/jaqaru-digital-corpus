# Piloto OCR Hardman: corre Tesseract (que/spa/que+spa) y EasyOCR sobre 3 paginas
# gold y reporta CER + conteo de apostrofos. Ejecutar desde la raiz del repo.
import subprocess, os, sys

PAGES = ["09", "24", "21"]
IMG = "data/raw/hardman-scan/page-{p}.jpg"
OUT = "data/processed/hardman/ocr-pilot"
TESS_ENV = dict(os.environ, TESSDATA_PREFIX=os.path.abspath("temp/tessdata"))

def run_tess(p, lang):
  out = f"{OUT}/p{p}_tes_{lang.replace('+','-')}"
  subprocess.run(["tesseract", IMG.format(p=p), out, "-l", lang, "--psm", "3"],
                 env=TESS_ENV, capture_output=True)
  return open(out + ".txt", encoding="utf-8", errors="replace").read()

def run_easyocr(p):
  import easyocr
  reader = easyocr.Reader(["es", "en"], gpu=False, verbose=False)
  lines = reader.readtext(IMG.format(p=p), detail=0, paragraph=True)
  return "\n".join(lines)

def norm(s):
  return " ".join(s.split())

def lev(a, b):
  # distancia de Levenshtein (CER = dist / len(ref))
  if len(a) < len(b): a, b = b, a
  prev = list(range(len(b) + 1))
  for i, ca in enumerate(a, 1):
    cur = [i]
    for j, cb in enumerate(b, 1):
      cur.append(min(prev[j] + 1, cur[-1] + 1, prev[j-1] + (ca != cb)))
    prev = cur
  return prev[-1]

results = {}
for p in PAGES:
  gold = norm(open(f"{OUT}/gold/p{p}.txt", encoding="utf-8").read())
  row = {"ref_len": len(gold), "ref_apos": gold.count("'")}
  for lang in ["que", "spa", "que+spa"]:
    hyp = norm(run_tess(p, lang))
    row[f"tes_{lang}"] = (lev(gold, hyp) / len(gold), hyp.count("'"))
  try:
    hyp = norm(run_easyocr(p))
    row["easyocr"] = (lev(gold, hyp) / len(gold), hyp.count("'"))
  except Exception as e:
    row["easyocr"] = (f"ERR {e}", 0)
  results[p] = row
  print(f"--- p{p} (ref {row['ref_len']} chars, {row['ref_apos']} apostrofes) ---")
  for k in ["tes_que", "tes_spa", "tes_que+spa", "easyocr"]:
    v = row[k]
    if isinstance(v[0], float):
      print(f"  {k:12s} CER={v[0]*100:5.2f}%  apostrofes={v[1]}")
    else:
      print(f"  {k:12s} {v[0]}")
  sys.stdout.flush()
