# Fase 2 Hardman: OCR tesseract -> CSVs conservadores.
# Ortografia Hardman preservada (aspirada ', glotalizada x-digrafo); la normalizacion
# al alfabeto oficial es un paso aparte (como farfan_normalize.py).
# Interlineal: pares clasificados sobre que+spa (espanol limpio) y el lado jaqaru se
# toma del run `que` cuando ambas configs producen el mismo numero de pares en la pagina.
# Salidas: data/processed/hardman-textos/{aligned,monolingual,glosario}.csv
# Inventario de paginas: docs/hardman/inventory.md
import csv, re, unicodedata

OCR = "data/processed/hardman-textos/ocr"
OUT = "data/processed/hardman-textos"

INTERLINEAL = ["15", "17", "18", "19", "20", "21", "22", "23"]
JQR_FULL = ["09", "10", "11"]
VOCAB_JQR = ["06", "07", "08"]  # headword jaqaru -> glosa espanola
VOCAB_ESP = ["12", "13", "14"]  # headword espanola -> glosa jaqaru
# p27-29: duplicado del texto jaqaru (ver inventario); no se extrae.

ESP_W = set("""el la los las le les con que quien se su sus un una unas dio dice dijo
entonces cuando pero asi no mas tambien pego pateo derecha izquierda cabeza brazo pie
pies zorro conejo sandia dueno duele ahi gente forma muneca munecas brea porton esquina
esquinas respuesta hablando seguro animal comiendo vendiendo protesto habia vez
hacienda patron peon cuidaba cuidar pierde todas noches alguien comia mando haga ponga
lado llego rato adentro voy entrar hablo hubo del al y o es esta soy eres tu este
amigo alla en cuanto sino""".split())

JQR_W = set("""ukat ukatq watqa may uka aka sawi palki palsh atqu kuniju jaqi jaq
sandill punkna aruma kutxiqa asindna kuydk putrir arriwata apsap jaypt qachiwtkasa
arshkitxi kunijuq atquq saynquym nurma briy iskinna paja purriwata qillqaq""".split())

XDIG = re.compile(r"\b\w*(?:kx|tx|chx|tsx|tyx|trx|qx|px)", re.IGNORECASE)

def read(p, cfg):
  return open(f"{OCR}/p{p}-{cfg}.txt", encoding="utf-8", errors="replace").read()

def fold(s):
  # quita acentos para el lookup (el OCR trae 'comia' y 'comia' segun el modelo)
  return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")

def clean_jqr(s):
  # Conservador: solo mojibake inequivoco de apostrofo. El apostrofo Hardman es U+0027.
  s = s.replace("”", "'").replace("’", "'").replace("‘", "'")
  s = s.replace('"', "'")
  # '!' entre letras en linea jaqaru = apostrofo OCR (p. ej. tz'!iq -> tz''iq)
  s = re.sub(r"(?<=\w)!(?=\w)", "'", s)
  return s

def clean_esp(s):
  # Comillas curvas/dobles en lineas espanolas son ruido (el dialogo usa < >).
  return re.sub(r"[“”’‘\"]", " ", s)

def classify(line):
  toks = [fold(t.strip(",.<?!>;¿¡")).lower() for t in line.split()]
  esp = sum(1 for t in toks if t in ESP_W)
  if esp >= 2 and not XDIG.search(line):
    return "esp"
  if "'" in line or XDIG.search(line):
    return "jqr"
  if sum(1 for t in toks if t in JQR_W) >= 1 and esp == 0:
    return "jqr"
  if esp >= 1:
    return "esp"
  return "other"

def pairs_of(cfg):
  # Devuelve {page: [(jqr_raw, esp_raw), ...]} con el orden del cuento.
  out = {}
  for p in INTERLINEAL:
    lines = [l.strip() for l in read(p, cfg).splitlines() if l.strip()]
    cur_jqr, cur_esp, page_pairs = [], [], []
    def flush():
      if cur_jqr and cur_esp:
        page_pairs.append((" ".join(cur_jqr), " ".join(cur_esp)))
    for l in lines:
      c = classify(l)
      if c == "jqr":
        if cur_esp:
          flush(); cur_jqr.clear(); cur_esp.clear()
        cur_jqr.append(l)
      elif c == "esp":
        cur_esp.append(l)
    flush()
    out[p] = page_pairs
  return out

def extract_interlineal():
  pq, pe = pairs_of("que"), pairs_of("quespa")
  rows, merged_pages, fallback_pages = [], [], []
  n = 0
  for p in INTERLINEAL:
    q, e = pq[p], pe[p]
    use_q_jqr = len(q) == len(e)
    (merged_pages if use_q_jqr else fallback_pages).append(p)
    src = q if use_q_jqr else e
    for i in range(len(e)):
      jqr_raw = (q[i][0] if use_q_jqr else e[i][0])
      esp_raw = e[i][1]
      n += 1
      rows.append((f"hp{p}-u{n:03d}", p, jqr_raw, clean_jqr(jqr_raw), esp_raw, clean_esp(esp_raw)))
  return rows, merged_pages, fallback_pages

def extract_monolingual():
  rows = []
  for p in JQR_FULL:
    for i, para in enumerate(x for x in read(p, "que").split("\n\n") if x.strip()):
      txt = " ".join(para.split())
      if len(txt) < 3:
        continue
      rows.append((f"hp{p}-m{i+1:03d}", p, txt, clean_jqr(txt)))
  return rows

def looks_jqr(tok):
  return "'" in tok or '"' in tok or XDIG.search(tok)

def split_vocab(line, jqr_first):
  # VOCAB_JQR: headword jaqaru (1-2 tokens; el 2.º solo si tambien parece jaqaru).
  # VOCAB_ESP: la glosa jaqaru empieza en el primer token con apostrofo/x-digrafo.
  toks = line.split()
  if jqr_first:
    k = 2 if len(toks) > 2 and looks_jqr(toks[1]) and not looks_jqr(toks[0]) else 1
    jqr, esp = " ".join(toks[:k]), " ".join(toks[k:])
  else:
    idx = next((i for i, t in enumerate(toks) if i > 0 and looks_jqr(t)), None)
    jqr, esp = (" ".join(toks[idx:]), " ".join(toks[:idx])) if idx else ("", "")
  # sanity: la glosa espanola no debe llevar apostrofos ni x-digrafos
  ok = bool(jqr and esp) and not looks_jqr(esp)
  return jqr, esp, ok

def extract_glosario():
  rows = []
  for p in VOCAB_JQR + VOCAB_ESP:
    jqr_first = p in VOCAB_JQR
    for i, l in enumerate(x.strip() for x in read(p, "quespa").splitlines() if x.strip()):
      if len(l) < 3 or l.upper() in ("ARU", "VOCABULARIO"):
        continue
      jqr, esp, ok = split_vocab(l, jqr_first)
      rows.append((f"hp{p}-g{i+1:03d}", p, l, jqr, esp, "no" if ok else "yes"))
  return rows

def main():
  aligned, merged, fallback = extract_interlineal()
  mono = extract_monolingual()
  glos = extract_glosario()

  with open(f"{OUT}/aligned.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["id", "page", "jqr_raw", "jqr", "esp_raw", "esp", "reviewed"])
    w.writerows([r + ("false",) for r in aligned])
  with open(f"{OUT}/monolingual.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["id", "page", "jqr_raw", "jqr", "reviewed"])
    w.writerows([r + ("false",) for r in mono])
  with open(f"{OUT}/glosario.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["id", "page", "raw", "jqr", "esp", "doubtful", "reviewed"])
    w.writerows([r + ("false",) for r in glos])

  assert all(r[2].strip() and r[5].strip() for r in aligned), "par con lado vacio"
  print(f"aligned: {len(aligned)} pares")
  print(f"  jqr desde `que` en paginas {merged}")
  print(f"  fallback a `que+spa` (conteos difieren) en: {fallback}")
  print(f"monolingual: {len(mono)} parrafos")
  nd = sum(1 for r in glos if r[5] == "yes")
  print(f"glosario: {len(glos)} lineas ({nd} dudosas sin split confiable)")
  bad = [r[0] for r in aligned if re.search(r"[eoéó]", r[3].split("<")[0])]
  print(f"aligned con e/o en jqr (diagnostico, revisar): {len(bad)} {bad[:5]}")

if __name__ == "__main__":
  main()
