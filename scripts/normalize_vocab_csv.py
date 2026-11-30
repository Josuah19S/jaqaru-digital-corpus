# Normaliza la ortografia jaqaru (columna `jqr`) al alfabeto oficial, sin tocar `jqr_raw`.
#
# Equivalencias (Neli Belleza + analogas por observacion). Se aplican en orden
# especifico->general por familia para que `ty`/`tr`/`ts` no consuman `tyh`/`trh`/`tsh`, etc.
#
# Uso (por defecto opera sobre el CSV ya limpio, en sitio):
#   python scripts/normalize_vocab_csv.py
#   python scripts/normalize_vocab_csv.py --in data/processed/belleza-vocabulario-jaqaru.clean.csv \
#                                         --out data/processed/belleza-vocabulario-jaqaru.clean.csv
#
# Columnas esperadas: id,jqr_raw,jqr,esp_raw,esp,pos,entry_type. Solo cambia `jqr`.

import csv
import re
import argparse
from pathlib import Path

# (A) indicadas por la linguista  +  (B) analogas por observacion
RULES = [
  # (A)
  ('tyh', "tx''"), ("ty'", "tx'"), ('ty', 'tx'),
  ('trh', "cx''"), ("tr'", "cx'"), ('tr', 'cx'),
  ('kh', "k''"), ('ph', "p''"), ('qh', "q''"),
  # (B) por observacion (misma estructura)
  ('tsh', "tz''"), ("ts'", "tz'"), ('ts', 'tz'),
  ('chh', "ch''"), ('th', "t''"),
]


def normalize(s):
  # `tsh` es ambiguo (lo advierte el propio libro): a veces es la africada aspirada
  # (p. ej. "atsha") y a veces `t`+`sh` (p. ej. "watshuta", "kitshu", o antes de los
  # sufijos -shu/-shi). Protegemos esos casos (tsh seguido de u/i) para no volverlos "tz''".
  s = re.sub(r'tsh(?=[ui])', '\x01', s)
  for a, b in RULES:
    s = s.replace(a, b)
  return s.replace('\x01', 'tsh')


def main():
  ap = argparse.ArgumentParser(description='Normaliza la ortografia de la columna jqr.')
  ap.add_argument('--in', dest='src', default='data/processed/belleza-vocabulario-jaqaru.clean.csv')
  ap.add_argument('--out', dest='dst', default=None, help='por defecto sobrescribe --in')
  args = ap.parse_args()
  dst = args.dst or args.src

  rows = list(csv.reader(open(args.src, encoding='utf-8')))
  header, data = rows[0], rows[1:]
  if 'jqr' not in header or 'jqr_raw' not in header:
    raise SystemExit('El CSV debe tener columnas jqr y jqr_raw (ejecuta antes clean_vocab_csv.py).')
  ijqr = header.index('jqr')

  changed = 0
  for r in data:
    new = normalize(r[ijqr])
    if new != r[ijqr]:
      changed += 1
      r[ijqr] = new

  out = Path(dst)
  out.parent.mkdir(parents=True, exist_ok=True)
  with out.open('w', encoding='utf-8', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(header)
    w.writerows(data)

  print(f'filas: {len(data)}  jqr cambiados: {changed}  -> {out}')


if __name__ == '__main__':
  main()
