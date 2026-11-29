# Unifica los CSV por fragmento del Vocabulario Jaqaru (Neli Belleza) en un solo
# corpus con renumeracion GLOBAL por seccion (ids unicos en todo el diccionario).
#
# Uso:
#   python scripts/merge_vocab_csv.py
#   python scripts/merge_vocab_csv.py --dir data/processed/belleza-vocabulario-jaqaru \
#                                     --out data/processed/belleza-vocabulario-jaqaru.csv
#
# Lee todos los p<ini>-<fin>.csv del directorio (ordenados por pagina inicial),
# concatena en ese orden y renumera por prefijo de seccion. La numeracion reinicia
# por seccion (como en cada CSV individual) pero continua entre fragmentos.

import re
import csv
import glob
import argparse
import collections
from pathlib import Path


def page_start(path):
  m = re.match(r'p(\d+)-(\d+)', Path(path).name)
  return int(m.group(1)) if m else 10 ** 9


def merge(input_dir, output_path):
  files = sorted(glob.glob(str(Path(input_dir) / 'p[0-9]*-[0-9]*.csv')), key=page_start)
  if not files:
    raise SystemExit(f'No se encontraron fragmentos p<ini>-<fin>.csv en {input_dir}')

  counter = collections.Counter()
  last = {}
  rows = []
  for fi, path in enumerate(files):
    with open(path, encoding='utf-8', newline='') as fh:
      reader = csv.reader(fh)
      next(reader)  # cabecera
      for r in reader:
        if len(r) != 5:
          raise SystemExit(f'Fila con {len(r)} columnas en {path}: {r}')
        # r[0] = "prefijo-nnn[_x]"  (el prefijo no contiene "-")
        m = re.match(r'^([^-]+)-(\d+)(_[a-z])?$', r[0])
        if not m:
          raise SystemExit(f'id inesperado en {path}: {r[0]}')
        pref, num, sub = m.group(1), m.group(2), m.group(3) or ''
        # clave (archivo, numero): dentro de un archivo las filas de un lema comparten
        # numero; al cambiar de archivo siempre es un lema nuevo (evita fusionar lemas
        # distintos que casualmente reusan el mismo numero local).
        key = (fi, num)
        if last.get(pref) != key:
          counter[pref] += 1
          last[pref] = key
        rows.append([f'{pref}-{counter[pref]:03d}{sub}'] + r[1:])

  out = Path(output_path)
  out.parent.mkdir(parents=True, exist_ok=True)
  with out.open('w', encoding='utf-8', newline='') as fh:
    fh.write('id,jqr_raw,esp_raw,pos,entry_type\n')
    for sid, jq, es, pos, et in rows:
      jq = jq.replace('"', '""')
      es = es.replace('"', '""')
      fh.write(f'{sid},"{jq}","{es}",{pos},{et}\n')

  lemas = sum(counter.values())
  print(f'fragmentos: {len(files)}  filas: {len(rows)}  lemas: {lemas}  -> {out}')
  # autochequeo: ids unicos
  assert len({r[0] for r in rows}) == len(rows), 'ids repetidos'


def main():
  ap = argparse.ArgumentParser(description='Unifica los CSV del vocabulario con ids globales.')
  ap.add_argument('--dir', default='data/processed/belleza-vocabulario-jaqaru',
                  help='directorio con los p<ini>-<fin>.csv')
  ap.add_argument('--out', default='data/processed/belleza-vocabulario-jaqaru.csv',
                  help='CSV unificado de salida')
  args = ap.parse_args()
  merge(args.dir, args.out)


if __name__ == '__main__':
  main()
