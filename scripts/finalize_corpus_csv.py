# Añade al corpus paralelo final (data/final/jaqaru-digital-corpus.csv) las filas
# `example` del vocabulario limpio: frases jaqaru = glosa, como pares `jqr,esp`.
# No borra los pares ya existentes en el corpus (se preservan).
#
# Uso: python scripts/finalize_corpus_csv.py
#   --in data/processed/belleza-vocabulario-jaqaru.clean.csv
#   --out data/final/jaqaru-digital-corpus.csv

import csv
import argparse
from pathlib import Path


def main():
  ap = argparse.ArgumentParser(description='Corpus final: ejemplos del vocabulario como pares.')
  ap.add_argument('--in', dest='src', default='data/processed/belleza-vocabulario-jaqaru.clean.csv')
  ap.add_argument('--out', dest='dst', default='data/final/jaqaru-digital-corpus.csv')
  args = ap.parse_args()

  rows = list(csv.reader(open(args.src, encoding='utf-8')))
  header, data = rows[0], rows[1:]
  iet = header.index('entry_type')
  ijqr, iesp = header.index('jqr'), header.index('esp')
  ejemplos = [[r[ijqr], r[iesp]] for r in data if r[iet] == 'example' and r[ijqr] and r[iesp]]

  dst = Path(args.dst)
  existentes = []
  if dst.exists():
    prev = list(csv.reader(dst.open(encoding='utf-8')))
    existentes = [r for r in prev[1:] if len(r) == 2 and any(c.strip() for c in r)]

  with dst.open('w', encoding='utf-8', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['jqr', 'esp'])
    w.writerows(existentes + ejemplos)

  print(f'pares previos: {len(existentes)}  ejemplos anadidos: {len(ejemplos)}  '
        f'total: {len(existentes) + len(ejemplos)}  -> {dst}')


if __name__ == '__main__':
  main()
