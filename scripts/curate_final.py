# -*- coding: utf-8 -*-
"""Curación de los datasets finales (aprobada por el autor, 2026-12-09).

El lado `jqr` de los finales no puede contener las vocales e/o del sistema
de 5 vocales (RD 0628-2010-ED: solo i/a/u). El diagnóstico mostró cuatro
causas, todas de la extracción y no del idioma:

1. Separador de variantes de Belleza " o " ("atxama o atxima") -> se divide
   en filas: la primera variante conserva el id, las siguientes llevan -vN.
2. Glosa española de Belleza contaminando el lado jaqaru ("estar a) akanki").
3. Columnas invertidas en los numerales tiktok (jqr='diez', esp='cxunka').
4. Préstamos/topónimos y filas rotas sin jaqaru recuperable -> se excluyen.

El ensamblador (notebooks/build_final.ipynb) aplica `aplicar_curacion`
ANTES del dedup, de modo que regenerar los finales es reproducible.
"""

# --- Exclusiones: sin jaqaru recuperable, fila rota o préstamo/topónimo ---
EXCLUIR = {
  'vocab': {
    'j-193': 'español puro en jqr',
    'k-070_a': 'fila rota: esp=")"',
    'ph-004': 'fila rota: esp=")"',
    'ph-005_a': 'fila rota: esp=")"',
    't-025': 'topónimo (Tambillo)',
    'l-025': 'topónimo (Lérida)',
    'w-117': 'nota del sufijo -s; esp inservible',
    'pt-139': 'préstamo Reniec',
    'pt-166': 'préstamo Reniec',
  },
  'corpus': {
    'tt-026': 'nombre propio (Neli)',
  },
}

# --- Lado jaqaru corregido: la glosa española de Belleza contaminaba jqr ---
CORREGIR_JQR = {
  'vocab': {
    'k-099': 'killanchu',  # el jaqaru estaba al final de la glosa
    'kh-013': "china k''aturu",  # la nota remite "Véase china k''aturu"
    'q-113': 'qulla',  # la nota termina en "...-qucxu qulla"; esp=hervir
  },
  'corpus': {
    'k-002_a': 'akanki',
    'k-073_e': 'kasu nura',
    'k-087_a': 'kawinkisa',
    'k-101_d': "kimsat'' kimsat''a",
    'p-057': 'papa nayra',
    'p-162': 'nira púrita',
    'q-002_a': 'qachisa',
    'q-004_a': 'qachkunasa',
    'q-047': 'intipsa qanqruwi ut nuriru, sayptamkasa',
    'qh-043': "narqu q''uta marka",
    'r-018_r': 'jalshkiri',  # nota gramatical de -na; esp=salida
    'u-172': 'uyuwiri jaqi',
    'w-086': 'wallqurptushu ikki',
    'tt-222': 'shim',  # tz'aka es pecho (ver tt-223)
    'tt-294': "k'ipcxa",  # lemma oficial kx-039_a del vocabulary
  },
}

# --- Columnas invertidas: numerales tiktok (jqr='diez', esp='cxunka') ---
INTERCAMBIAR = {f'tt-{i:03d}' for i in range(183, 194)}

# --- Una fila -> varias: variantes separadas por texto español ---
# cada entrada: (jqr, esp|None); None conserva el esp original
DIVIDIR = {
  'corpus': {
    'r-035_o': [('iluru', None), ('kacxuru', None)],
    'tt-223': [("tz'aka", 'pecho'), ("q'utxu", 'hombro')],
  },
}


def separar_variantes(filas):
  """Divide el separador de variantes de Belleza ' o ' en filas -v2, -v3...

  La primera variante conserva el id original; las siguientes llevan sufijo
  -vN para mantener la trazabilidad al lema fuente.
  """
  salida = []
  for fila in filas:
    if ' o ' not in fila['jqr']:
      salida.append(fila)
      continue
    partes = [p.strip() for p in fila['jqr'].split(' o ')]
    nueva = dict(fila)
    nueva['jqr'] = partes[0]
    salida.append(nueva)
    for n, variante in enumerate(partes[1:], 2):
      copia = dict(fila)
      copia['id'] = f"{fila['id']}-v{n}"
      copia['jqr'] = variante
      salida.append(copia)
  return salida


def aplicar_curacion(filas, dataset, stats=None):
  """Aplica a un dataset final las curaciones aprobadas por el autor.

  Orden: intercambiar -> dividir -> corregir jqr -> separar variantes
  ' o ' -> excluir. Devuelve las filas curadas y anota los conteos en
  `stats` (prefijo curacion_*) para el resumen del ensamblador.
  """
  stats = stats if stats is not None else {}
  excluir = EXCLUIR.get(dataset, {})
  corregir = CORREGIR_JQR.get(dataset, {})
  dividir = DIVIDIR.get(dataset, {})

  def anota(clave):
    stats[clave] = stats.get(clave, 0) + 1

  salida = []
  for fila in filas:
    id_ = fila['id']
    if id_ in excluir:
      anota(f'curacion_excluidas_{dataset}')
      continue
    if dataset == 'corpus' and id_ in INTERCAMBIAR:
      fila = dict(fila, jqr=fila['esp'], esp=fila['jqr'])
      anota('curacion_intercambiadas')
    if id_ in dividir:
      for n, (jqr, esp) in enumerate(dividir[id_], 1):
        copia = dict(fila)
        copia['jqr'] = jqr
        if esp is not None:
          copia['esp'] = esp
        if n > 1:
          copia['id'] = f"{id_}-v{n}"
        salida.append(copia)
      anota(f'curacion_divididas_{dataset}')
      continue
    if id_ in corregir:
      fila = dict(fila, jqr=corregir[id_])
      anota(f'curacion_corregidas_{dataset}')
    salida.append(fila)

  antes = len(salida)
  salida = separar_variantes(salida)
  stats[f'curacion_variantes_{dataset}'] = len(salida) - antes
  return salida


if __name__ == '__main__':
  # autoprueba con filas de juguete que ejercitan las cuatro acciones
  import sys
  sys.stdout.reconfigure(encoding='utf-8', errors='replace')
  filas = [
    {'id': 'tt-183', 'source': 'belleza-tiktok', 'jqr': 'diez', 'esp': 'cxunka', 'type': 'phrase', 'reviewed': 'false'},
    {'id': 'tt-026', 'source': 'belleza-tiktok', 'jqr': 'Shutxinq Neliwa', 'esp': 'Mi nombre es Neli', 'type': 'phrase', 'reviewed': 'false'},
    {'id': 'a-001', 'source': 'belleza-vocabulario', 'jqr': 'atxama o atxima', 'esp': 'avisar', 'type': 'phrase', 'reviewed': 'false'},
    {'id': 'r-035_o', 'source': 'belleza-vocabulario', 'jqr': 'iluru ponerse ropa, kacxuru', 'esp': 'ponerse manta', 'type': 'phrase', 'reviewed': 'false'},
  ]
  curadas = aplicar_curacion(filas, 'corpus')
  ids = [f['id'] for f in curadas]
  assert 'tt-183' in ids and dict(curadas[0])['jqr'] == 'cxunka', 'swap falló'
  assert 'tt-026' not in ids, 'exclusión falló'
  assert 'a-001' in ids and 'a-001-v2' in ids, 'separador de variantes falló'
  assert 'r-035_o' in ids and 'r-035_o-v2' in ids, 'división falló'
  assert all(' o ' not in f['jqr'] and 'diez' != f['jqr'] for f in curadas)
  print('curate_final: autoprueba PASS (', len(curadas), 'filas )')
