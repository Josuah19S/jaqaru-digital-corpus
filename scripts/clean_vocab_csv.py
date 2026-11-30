# Limpieza CONSERVADORA del vocabulario unificado: agrega columnas `jqr` y `esp`
# (versiones limpias) manteniendo intactas `jqr_raw`/`esp_raw` como procedencia.
#
# Uso:
#   python scripts/clean_vocab_csv.py
#   python scripts/clean_vocab_csv.py --in data/processed/belleza-vocabulario-jaqaru.csv \
#                                     --out data/processed/belleza-vocabulario-jaqaru.clean.csv
#
# Reglas (seguras, no reescriben contenido):
#  - apostrofos tipograficos -> '
#  - quitar siglas bibliograficas (TMX-JCT, JMBF, SB, II, MH; incluidas variantes OCR espaciadas)
#  - unir guiones de corte de linea (sola-mente -> solamente), salvo guiones legitimos
#  - eliminar parentesis colgantes / vacios y espacios de sobra; recortar puntuacion final
# Las filas problematicas conocidas (~4 articulos de sufijo) se dejan igual: no se inventan
# reglas arriesgadas. Si una limpieza dejara vacio un campo, se conserva el texto raw.

import re
import csv
import argparse
from pathlib import Path

# Guiones intencionales: no se deben unir.
LEGIT_HYPHEN = {'amit-ralladura', 'asindaw-tha'}


def join_ocr_hyphens(s):
  def repl(m):
    seg = m.group(0)
    return seg if seg.lower() in LEGIT_HYPHEN else re.sub(r'-+\s*', '', seg)
  return re.sub(r'[^\W\d_]+(?:-\s*[^\W\d_]+)+', repl, s, flags=re.UNICODE)


def clean(s):
  s = s.replace('’', "'").replace('‘', "'").replace('ʼ', "'").replace('´', "'")
  # siglas bibliograficas (con o sin parentesis; se tolera OCR espaciado "t m x-j c t")
  s = re.sub(r'\(\s*t\s*m\s*x\s*-?\s*j\s*c\s*t\s*\)', ' ', s, flags=re.I)
  s = re.sub(r'\(\s*j\s*m\s*b\s*f\s*\)', ' ', s, flags=re.I)
  s = re.sub(r'\((?:tmx-jct|jmbf|sb|ii|mh)\)', ' ', s, flags=re.I)
  s = re.sub(r'\btmx-jct\b', ' ', s, flags=re.I)
  s = re.sub(r'\bjmbf?\b', ' ', s, flags=re.I)
  # guiones de corte de linea
  s = join_ocr_hyphens(s)
  # parentesis vacios / colgantes
  s = re.sub(r'\(\s*\)', ' ', s)
  s = re.sub(r'\s+', ' ', s).strip()
  s = s.strip(' ,;.')
  while s.endswith('(') or s.endswith(' )'):
    s = s[:-1].rstrip(' ,;.')
  return re.sub(r'\s+', ' ', s).strip()


def main():
  ap = argparse.ArgumentParser(description='Limpieza conservadora del vocabulario unificado.')
  ap.add_argument('--in', dest='src', default='data/processed/belleza-vocabulario-jaqaru.csv')
  ap.add_argument('--out', dest='dst', default='data/processed/belleza-vocabulario-jaqaru.clean.csv')
  args = ap.parse_args()

  rows = list(csv.reader(open(args.src, encoding='utf-8')))
  header, data = rows[0], rows[1:]

  changed = empty = 0
  out = []
  for r in data:
    sid, jqr_raw, esp_raw, pos, et = r
    jqr = clean(jqr_raw) or jqr_raw.strip()
    esp = clean(esp_raw) or esp_raw.strip()
    if not jqr or not esp:
      empty += 1
    if jqr != jqr_raw or esp != esp_raw:
      changed += 1
    out.append([sid, jqr_raw, jqr, esp_raw, esp, pos, et])

  dst = Path(args.dst)
  dst.parent.mkdir(parents=True, exist_ok=True)
  with dst.open('w', encoding='utf-8', newline='') as fh:
    fh.write('id,jqr_raw,jqr,esp_raw,esp,pos,entry_type\n')
    for sid, jqr_raw, jqr, esp_raw, esp, pos, et in out:
      q = lambda v: '"' + v.replace('"', '""') + '"'
      fh.write(f'{sid},{q(jqr_raw)},{q(jqr)},{q(esp_raw)},{q(esp)},{pos},{et}\n')

  print(f'filas: {len(out)}  cambiadas: {changed}  vacias: {empty}  -> {dst}')


if __name__ == '__main__':
  main()
