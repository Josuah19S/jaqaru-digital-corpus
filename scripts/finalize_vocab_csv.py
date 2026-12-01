# Genera data/final/jaqaru-vocabulary.csv desde el corpus limpio: solo lemas,
# sin columnas raw (id,jqr,esp,pos).
#
# Uso: python scripts/finalize_vocab_csv.py
#   --in data/processed/belleza-vocabulario-jaqaru.clean.csv
#   --out data/final/jaqaru-vocabulary.csv

import csv
import argparse
from pathlib import Path

def main():
  ap = argparse.ArgumentParser(description='Dataset final de lemas del vocabulario.')
  ap.add_argument('--in', dest='src', default='data/processed/belleza-vocabulario-jaqaru.clean.csv')
  ap.add_argument('--out', dest='dst', default='data/final/jaqaru-vocabulary.csv')
  args = ap.parse_args()

  rows = list(csv.reader(open(args.src, encoding='utf-8')))
  header, data = rows[0], rows[1:]
  iet = header.index('entry_type')
  keep = [header.index(c) for c in ('id', 'jqr', 'esp', 'pos')]

  out = [[r[i] for i in keep] for r in data if r[iet] == 'lemma']

  dst = Path(args.dst)
  dst.parent.mkdir(parents=True, exist_ok=True)
  with dst.open('w', encoding='utf-8', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['id', 'jqr', 'esp', 'pos'])
    w.writerows(out)

  print(f'lemas: {len(out)}  -> {dst}')
  assert len({r[0] for r in out}) == len(out), 'ids repetidos'


if __name__ == '__main__':
  main()
