# Extrae un fragmento del Vocabulario Jaqaru-Espanol (Neli Belleza) a CSV estricto
# segun prompts/extraction-vocabulary.md -> columnas: id,jqr_raw,esp_raw,pos,entry_type
#
# Uso: python scripts/belleza_vocab_csv.py <entrada.txt> <salida.csv> [--prefijo a]
#
# El .txt debe venir de pdf_to_text.py (texto plano del PDF).

import re
import sys
import argparse
from pathlib import Path

L = r'[^\W\d_]'  # una letra unicode

POS_LIST = ['v. i.', 'v. t.', 'pron. rel.', 'p. e.', 'adj. y s.', 's. y adj.',
  's. o adj.', 'adj. o s.', 's.', 'v.', 'adj.', 'adv.', 'intj.',
  'pron.', 'suf.', 'pref.', 'conj.', 'onom.']
POS_ALT = '|'.join(re.escape(p) for p in POS_LIST)
POS_RE = re.compile(r'(?<!' + L + r')(?:' + POS_ALT + r')', re.UNICODE)

# lema al inicio de linea: palabra (con variantes "o"/"y"/","), homografo opcional,
# luego pos o V. El punto puede ir antes o despues del homografo ("arpa. (2) s.").
WORD = (r'-?' + L + r"(?:[\w’'-]*)(?:(?:\s*,\s*|\s+(?:o|y)\s+)" + L
  + r"[\w’'-]*)*")
HEAD_POS_RE = re.compile(r'^(?P<word>' + WORD + r')\s*\.?\s*(?:\((?P<hom>\d+)\))?\.?\s*(?=' + POS_ALT + r')', re.UNICODE)
HEAD_REF_RE = re.compile(r'^(?P<word>' + WORD + r')\s*\.?\s*(?:\((?P<hom>\d+)\))?\.?\s*V\.', re.UNICODE)

PROPER = ["Llanura de Ayza", "Ayza Alta", "Arqa Aysha", "Aysha Pampa", "Asarpatsa",
  "Añtyiqi", "Ariychushu", "César Sanabria", "Aysha", "Ayza", "Yauyos",
  "Tupe", "Vichca", "Colca", "Cachuy", "Sanabria"]


def cut_header(lines):
  """Descarta lo anterior al encabezado de la seccion A (linea que es solo 'A')."""
  for i, ln in enumerate(lines):
    if ln.strip() == 'A':
      return lines[i + 1:]
  return lines


def preprocess(text):
  # casos especiales de notas *** antes del borrado generico
  text = text.replace('***de juntar***', 'de juntar')
  text = text.replace('***asinda. s. hacienda.***', '\n@@ENTRY@@ asinda. s. hacienda.\n')
  text = text.replace('***jurisdicción de Tupe)***', ' ')
  text = text.replace('***cerca de Colca)***', ' ')
  # notas editoriales restantes: ***...*** se borran con su contenido (variantes
  # ortograficas como "***aatsts'a, aatsts'ishi***"). El tope de 220 chars evita
  # que una nota sin cerrar ("***atrmi") se trague hasta el siguiente *** lejano.
  text = re.sub(r'\*\*\*(?:(?!\*\*\*).){0,220}?\*\*\*', ' ', text, flags=re.S)
  text = re.sub(r'\*\*\*[^\n]*', ' ', text)
  text = text.replace('***', ' ')
  text = text.replace('= =', '=')
  # siglas bibliograficas y notas de uso
  text = re.sub(r'\((?:TMX-JCT|SB|JMBF|MH|II)\)', ' ', text)
  text = re.sub(r'\((?:u\. a\.|u\.a\.)\)', ' ', text)
  return text


def dehyphenate(s):
  s = re.sub(r'(' + L + r")-\s+(?=" + L + ')', r'\1', s)
  s = re.sub(r'(^|[\s(])-\s+(?=' + L + ')', r'\1-', s)
  return s


def clean_markup(s):
  s = s.replace('’', "'").replace('‘', "'").replace('ʼ', "'")
  s = dehyphenate(s)
  s = re.sub(r'(?<!\*)\*\*\*(?!\*)', ' ', s)
  s = re.sub(r'\*+', '', s)
  s = re.sub(r'\s+', ' ', s)
  return s.strip()


def lower_keep_proper(s):
  for i, p in enumerate(PROPER):
    s = s.replace(p, f'\x00{i}\x00')
  s = s.lower()
  for i, p in enumerate(PROPER):
    s = s.replace(f'\x00{i}\x00', p)
  return s


def drop_long_parens(s):
  res, i, n = [], 0, len(s)
  while i < n:
    if s[i] == '(':
      depth, j = 1, i + 1
      while j < n and depth:
        if s[j] == '(':
          depth += 1
        elif s[j] == ')':
          depth -= 1
        j += 1
      grp = s[i:j]
      res.append(grp if len(grp) <= 62 else ' ')
      i = j
    else:
      res.append(s[i])
      i += 1
  return ''.join(res)


def fix_questions(s):
  # "?palabra...!" -> "¡...!", "?palabra...?" -> "¿...?"
  # Solo el '?' de apertura: va tras inicio/espacio/puntuacion y antes de una letra
  # (puede haber espacios: "? cuánto cuesta?"). El '?' de cierre tras letra se deja.
  out = list(s)
  n = len(s)
  for i, ch in enumerate(s):
    if ch != '?' or (i > 0 and (s[i - 1].isalnum() or s[i - 1] in "')]")):
      continue
    j = i + 1
    while j < n and s[j].isspace():
      j += 1
    if j >= n or not re.match(L, s[j]):
      continue
    k = j
    closer = None
    while k < n:
      if s[k] in '?!':
        closer = s[k]
        break
      k += 1
    out[i] = '¡' if closer == '!' else '¿'
  return ''.join(out)


def finalize_esp(s):
  s = clean_markup(s)
  s = drop_long_parens(s)
  s = re.sub(r'\(V\.\s*[^)]*\)', ' ', s)   # "(V. inti)" dentro de glosa
  s = re.sub(r'\bV\.\s.*$', '', s)          # "V. ref." al final
  s = s.strip()
  s = s.strip(' ,;.')
  s = re.sub(r'\(\s*$', '', s)              # parentesis abierto colgante
  s = lower_keep_proper(s)
  s = fix_questions(s)
  s = re.sub(r'([¿¡])\s+', r'\1', s)
  s = re.sub(r'\s+', ' ', s).strip()
  return s


def finalize_jqr(s):
  s = clean_markup(s)
  s = re.sub(r'\.\s*(?:o|y)\s*', ' o ', s)      # "aktraqt'a. o aktraqts'a"
  s = re.sub(r'\s*\(\d+\)\s*$', '', s)          # homografo final "(1)"/"(2)"
  s = s.replace('.', ' ')
  s = s.strip(' ,;.')
  s = lower_keep_proper(s)
  s = re.sub(r'\s+', ' ', s).strip()
  return s


def split_top(s, delims=',;'):
  parts, buf, depth = [], [], 0
  for ch in s:
    if ch == '(':
      depth += 1
    elif ch == ')':
      depth = max(0, depth - 1)
    if ch in delims and depth == 0:
      parts.append(''.join(buf))
      buf = []
    else:
      buf.append(ch)
  parts.append(''.join(buf))
  return parts


def find_top_eq(s):
  depth = 0
  for i, ch in enumerate(s):
    if ch == '(':
      depth += 1
    elif ch == ')':
      depth = max(0, depth - 1)
    elif ch == '=' and depth == 0:
      return i
  return -1


def senses_and_examples(deftext):
  """Divide por ';' en clausulas. Una clausula con '=' es ejemplo(s):
  la frase jaqaru va a la izquierda del '=', las comas dentro de la frase
  (p.ej. "ujarkunja ..., pushi nanq'aru") o de la traduccion no la cortan.
  Las clausulas sin '=' se parten por ',' en acepciones."""
  out = []
  for clause in split_top(deftext, ';'):
    clause = clause.strip()
    if not clause:
      continue
    # "quizá. Ej.: najwashi arkutu = quizá me llama" -> sentido "quizá" + ejemplo
    m = re.search(r'\bEj\.?\s*:\s*', clause)
    if m:
      prem = clause[:m.start()].strip(' ,;.')
      for seg in split_top(prem, ','):
        seg = seg.strip()
        if seg:
          out.append({'kind': 'sense', 'text': seg})
      clause = clause[m.end():]
    if find_top_eq(clause) < 0:
      for seg in split_top(clause, ','):
        seg = seg.strip()
        if seg:
          out.append({'kind': 'sense', 'text': seg})
      continue
    prefix = ''
    seen_eq = False
    for seg in split_top(clause, ','):
      seg = seg.strip()
      if not seg:
        continue
      eqi = find_top_eq(seg)
      if eqi >= 0:
        left, right = seg[:eqi], seg[eqi + 1:]
        phrase = (prefix + ', ' + left).strip() if prefix else left.strip()
        prefix = ''
        seen_eq = True
        out.append({'kind': 'example', 'jqr': phrase, 'esp': right.strip()})
      elif seen_eq and out and out[-1]['kind'] == 'example':
        out[-1]['esp'] = (out[-1]['esp'] + ', ' + seg).strip(' ,')
      else:
        prefix = (prefix + ', ' + seg).strip(' ,')
  return out


SIMPLE_POS = {'s.': 's', 'v.': 'v', 'adj.': 'adj', 'adv.': 'adv', 'intj.': 'intj',
  'pron.': 'pron', 'suf.': 'suf', 'pref.': 'pref', 'conj.': 'conj',
  'onom.': 'onom'}


def norm_pos(p):
  p = p.strip()
  if p in SIMPLE_POS:
    return SIMPLE_POS[p]
  # multi-token y compuestas conservan su forma canonica ("v. i.", "p. e.", "adj. y s.")
  return p


def last_top_semicolon(s):
  depth = 0
  idx = -1
  for i, ch in enumerate(s):
    if ch == '(':
      depth += 1
    elif ch == ')':
      depth = max(0, depth - 1)
    elif ch == ';' and depth == 0:
      idx = i
  return idx


def split_wordgroups(chunk):
  """Devuelve lista de (word, pos, deftext) para un chunk sin '║'."""
  markers = [(m.start(), m.end(), m.group(0)) for m in POS_RE.finditer(chunk)]
  if not markers:
    return []
  groups = []
  prev_word = None
  for i, (s, e, pos) in enumerate(markers):
    region_start = markers[i - 1][1] if i > 0 else 0
    region = chunk[region_start:s]
    def_prev = None
    if i == 0:
      word = region.strip().rstrip('.').strip()
    else:
      idx = last_top_semicolon(region)
      tail = region[idx + 1:] if idx >= 0 else region
      candidate = tail.strip().rstrip('.').strip()
      if not candidate:
        # cambio de categoria del mismo lema ("; adj. ...")
        word = prev_word
        def_prev = region
      else:
        word = candidate
        def_prev = region[:idx]
    if def_prev is not None:
      groups[-1] = (groups[-1][0], groups[-1][1], def_prev)
    groups.append([word, pos, None])
    prev_word = word
  groups[-1][2] = chunk[markers[-1][1]:]
  return [tuple(g) for g in groups]


def build_blocks(lines):
  blocks = []
  for raw in lines:
    line = raw.strip()
    if not line:
      continue
    if line.startswith('@@ENTRY@@'):
      line = line.replace('@@ENTRY@@', '').strip()
      blocks.append(line)
      continue
    is_head = bool(HEAD_POS_RE.match(line) or HEAD_REF_RE.match(line))
    # toponimo sin pos: "Aysha. Ayza (...)"
    if not is_head and re.match(r'^(Aysha|Añtyiqi|Asarpatsa)\.\s', line):
      is_head = True
    # Solo cuenta como entrada nueva si el bloque previo termino (punto, !, ?).
    # Si la linea anterior quedo cortada ("... atymiri o"), la linea que sigue
    # con "palabra. s." es continuacion del lema, no una entrada nueva.
    prev_done = bool(blocks) and blocks[-1].rstrip().endswith(('.', '!', '?', ')', ']', '"'))
    if not blocks or (is_head and prev_done):
      blocks.append(line)
    else:
      blocks[-1] += ' ' + line
  return blocks


def parse_block(block):
  """Un bloque = una entrada principal (puede traer subentradas '║').
  Devuelve lista de lemas: [(word, pos, rows)] con rows ya resueltas a
  (kind, jqr_or_None, esp)."""
  lemmas = []
  for sub in block.split('║'):
    groups = split_wordgroups(sub)
    if not groups:
      # toponimo sin categoria gramatical ("Aysha. Ayza (...); Arqa Aysha = ...")
      m = re.match(r'^([^\W\d_][\w’\'-]*)\.\s+(.*)$', sub.strip(), re.S | re.UNICODE)
      if m and m.group(1) in PROPER:
        groups = [(m.group(1), '', m.group(2))]
    cleaned = []
    for word, pos, deftext in groups:
      w = finalize_jqr(word)
      # referencia pura "V. ..." se descarta
      if not w:
        continue
      d = (deftext or '').strip()
      if re.match(r'^V\.', d):
        continue
      items = senses_and_examples(d)
      rows = []
      for it in items:
        if it['kind'] == 'example':
          jq = finalize_jqr(it['jqr'])
          es = finalize_esp(it['esp'])
          if jq and es:
            rows.append(('example', jq, es))
        else:
          es = finalize_esp(it['text'])
          if es:
            rows.append(('lemma', None, es))
      if not rows:
        continue
      cleaned.append((w, norm_pos(pos), rows))
    # fusiona grupos consecutivos con el mismo lema (cambio de categoria)
    for w, pos, rows in cleaned:
      if lemmas and lemmas[-1][0] == w:
        lemmas[-1][2].extend((pos, r) for r in rows)
      else:
        lemmas.append([w, pos, [(pos, r) for r in rows]])
  return lemmas


def main():
  ap = argparse.ArgumentParser()
  ap.add_argument('entrada')
  ap.add_argument('salida')
  ap.add_argument('--prefijo', default='a')
  args = ap.parse_args()

  text = Path(args.entrada).read_text(encoding='utf-8')
  lines = cut_header(text.splitlines())
  text = preprocess('\n'.join(lines))
  lines = text.splitlines()

  blocks = build_blocks(lines)
  out_rows = []
  n = 0
  for block in blocks:
    for w, pos0, rows in parse_block(block):
      n += 1
      multi = len(rows) > 1
      for k, (pos, row) in enumerate(rows):
        kind, jq, es = row
        sid = f'{args.prefijo}-{n:03d}'
        if multi:
          sid += '_' + chr(ord('a') + k)
        if kind == 'example':
          out_rows.append([sid, jq, es, '', 'example'])
        else:
          out_rows.append([sid, w, es, pos, 'lemma'])

  out = Path(args.salida)
  out.parent.mkdir(parents=True, exist_ok=True)
  with out.open('w', encoding='utf-8', newline='') as f:
    f.write('id,jqr_raw,esp_raw,pos,entry_type\n')
    for sid, jq, es, pos, et in out_rows:
      jq = jq.replace('"', '""')
      es = es.replace('"', '""')
      f.write(f'{sid},"{jq}","{es}",{pos},{et}\n')
  print(f'filas: {len(out_rows)}  lemas: {n}  -> {out}')


if __name__ == '__main__':
  main()
