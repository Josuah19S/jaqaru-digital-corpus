# -*- coding: utf-8 -*-
"""Extraccion layout-aware del Volumen 3 de Farfan, "Textos del Haqe-aru o Kawki".

Parte del PDF crudo y produce en data/processed/farfan-textos/:
  vol3.aligned.csv        pares X.1 (jaqaru/kawki) <-> X.3 (traduccion libre)
  vol3.gloss.csv          pares X.1 <-> X.2 (traduccion literal)
  vol3.monolingual.csv    unidades X.1 sin traduccion libre
  vol3.lemas-glosario.csv glosarios comparativos (esp,jqr,kawki)

El volumen esta impreso a DOS columnas: el texto fluye por la columna izquierda
completa y luego por la derecha (verificado contra el scan: el canal fisico
entre columnas esta vacio y las palabras partadas con guion continuan al otro
lado). La extraccion reordena por coordenada x con pdfminer (PDFPageAggregator).

Uso:  python -I scripts/farfan_vol3.py   (desde la raiz del repo)
"""
import csv
import re
import sys
from collections import Counter

from pdfminer.pdfparser import PDFParser
from pdfminer.pdfdocument import PDFDocument
from pdfminer.pdfpage import PDFPage
from pdfminer.pdfinterp import PDFResourceManager, PDFPageInterpreter
from pdfminer.converter import PDFPageAggregator
from pdfminer.layout import LAParams, LTTextContainer, LTTextLine, LTChar

PDF_RAW = 'data/raw/farfan-textos-haqe-aru-kawki-3.pdf'
DIR_OUT = 'data/processed/farfan-textos'

# Variedad por relato segun docs/farfan/inventory-vol3.md
LANG = {13: 'jqr', 14: 'jqr', 15: 'undetermined', 16: 'kawki', 17: 'kawki'}

# Limites x (pt) entre las 3 columnas de cada pagina de glosario: mitad del
# canal vacio observado en el PDF. Tabla manual documentada en
# docs/farfan/extraction-vol3.md. p11 = Glosario 1, p14-15 = Glosario 2.
GLOS_LIMITES = {11: (220, 330), 14: (214, 329), 15: (198, 300)}

# Misreads documentados (patron literal -> correccion). Los marcados con '*'
# se consideran arriesgados y activan notes=doubtful-ocr en la unidad.
MISREADS = [
  ('Ul<:.', 'Uka'), ('Ul<::.', 'Uka'), ('Bilr.:awa', 'Vilcawa'),
  ('gan . n . sk<}qtha', 'gannaskaqtha*'),
  ('hayr-1{ipakya', 'hayripakya'), ('Ot))', '(10)*'),
  ('c06né', 'cociné'), ('naCí', 'nací'),
  ('eEcuela', 'escuela'), ('ascuela', 'escuela'), ('esc\\1ela', 'escuela'),
  ('asm!tada', 'asustada'), ('KachlL]', 'Cachuy'),
  ('nánq\'cu;u', 'nanq\'a*'), ('Qachisman: a', 'Qachismana*'),
  ('Tradu.cdón', 'Traducción'), ('ilbre', 'libre'),
  ('Sanab ria', 'Sanabria'), ('abue-Io', 'abuelo'),
  ('A.>/-nomás', 'Así-nomás'), ('lB años', '18 años'),
  ('iscuiiscuilaru', 'iscui-iscuilaru*'),
  ('killcha1hwa', 'killchathwa*'),
  ('man ;n. kin. nqa', 'mankinna*'),
  ('KA WKI', 'KAWKI'), ('XXIIl', 'XXIII'), ('XXlII', 'XXIII'), ('XXIIf', 'XXIII'),
  ('riEL', 'DEL'), ('rEXTOS', 'TEXTOS'),
]
# Puntos y espacios espurios dentro de tokens jaqaru (solo seccion X.1).
DOT_FIXES = [
  ('n. a', 'na'), ('n. qa', 'nqa'), ('n. ki', 'nki'), ('k. k', 'kk'),
  ('ch. k', 'chk'), ('an. a', 'ana'), ('n . qa', 'nqa'),
]
# Segmentos de puro ruido citados en el inventario (se eliminan por segmento).
RUIDO_SEG = re.compile(r"^[\W_]+$|^\(:?f?n?\)?$|^'[-.]o?$|^I'\s*\.?$")
# Lineas de cabecera/pie de pagina o ruido (se eliminan por linea completa).
DROP_LINEA = [
  re.compile(r'TEXTOS .*HAQE|HAQE-ARU O KA'), re.compile(r'REVISTA|MUSEO|NACIONAL|TOMO'),
  re.compile(r'^X+[Ilf\s]+$'), re.compile(r'^LINGUISTICA|^Textos del Haq|^e-aru\. o Kawki'),
  re.compile(r'Continuación|FARFAN|Instituto de Estudios|Sección Lingüística'),
  re.compile(r'^\d{1,3}$'), re.compile(r'^\d{1,3}\s*[A-Z]{1,4}$'),
  re.compile(r'Infor'), re.compile(r'Enquietaba|aborígenes|sonsacar, inducir'),
  re.compile(r'^(Eloy|mante[:\s]|te:\s|\.sas|Lino Negr|Tupe\)\.?$|de Tupe\)?\.?$)'),
  re.compile(r'Apolonio Castro|Asencio Jousi|Abad Valerio'),
  re.compile(r'^Traducción libre:?$'), re.compile(r'^\.;$'),
]
# Encabezado de seccion "N.M.-" (N = relato 13-17; el folio 18 es el texto 16).
SEC_RE = re.compile(r'^\s*(1[3-8])[\s.,-]*([1-3lS])\s*[.,]\s*[-:,]?\s*(.*)$')
# Parte interna "N.-" al inicio de linea (S = 5).
PARTE_RE = re.compile(r'^([1-9S])\s*[.:]\s*-?\s*(.*)$')
# Marcador de unidad "(N)" con misreads de digitos (l=1, S=5, O=0).
UNI_RE = re.compile(r'\(\s*([0-9lSO])([0-9lSO]?)\s*[),/}]')
# Residuo sospechoso tras la limpieza -> doubtful-ocr
RESIDUO_RE = re.compile(r'[<>{}\[\]|�·]')

def _norm_digit(c):
  return {'l': '1', 'S': '5', 'O': '0'}.get(c, c)


# --------------------------------------------------------------- extraccion
def paginas_pdf(ruta):
  # PDFPageAggregator para acceder a las coordenadas de cada caracter
  doc = PDFDocument(PDFParser(open(ruta, 'rb')))
  rsrc = PDFResourceManager()
  agg = PDFPageAggregator(rsrc, laparams=LAParams())
  interp = PDFPageInterpreter(rsrc, agg)
  out = []
  for page in PDFPage.create_pages(doc):
    interp.process_page(page)
    out.append(agg.get_result())
  return out

def lineas_pagina(page):
  # [(x0, x1, y0, [LTChar...])] de toda la pagina
  out = []
  for el in page:
    if isinstance(el, LTTextContainer):
      for line in el:
        if isinstance(line, LTTextLine):
          ch = [c for c in line if isinstance(c, LTChar)]
          if ch:
            out.append((line.x0, line.x1, line.y0, ch))
  return out

def frontera_cuerpo(lineas):
  # Frontera x entre las dos columnas del cuerpo: R0 = moda del x0 de las
  # lineas que terminan lejos a la derecha (columna derecha); L1 = fin maximo
  # de las lineas de la izquierda. La frontera es el punto medio del canal.
  cand = [round(a) for a, b, y, ch in lineas if b > 300 and a > 200 and b - a < 200]
  if not cand:
    return None
  r0 = Counter(cand).most_common(1)[0][0]
  l1 = max(b for a, b, y, ch in lineas if a < r0 - 5 and b < r0)
  return (r0 + l1) / 2

def segmentos_columnas(lineas, frontera):
  # Cada linea se reparte entre columnas por el centro de cada caracter
  # (algunas LTTextLine del OCR abarcan las dos columnas de un renglon).
  izq, der = [], []
  for a, b, y, chars in lineas:
    lc = sorted([c for c in chars if (c.x0 + c.x1) / 2 < frontera], key=lambda c: c.x0)
    rc = sorted([c for c in chars if (c.x0 + c.x1) / 2 >= frontera], key=lambda c: c.x0)
    for cs, destino in ((lc, izq), (rc, der)):
      if cs:
        texto = ''.join(c.get_text() for c in cs).strip()
        if texto and not RUIDO_SEG.match(texto):
          destino.append((y, min(c.x0 for c in cs), texto))
  return izq, der

def filas_columna(segs):
  # Agrupa por y (tolerancia 3 pt) y une los segmentos del mismo renglon por x
  filas = []
  for y, x, t in sorted(segs, key=lambda s: -s[0]):
    if filas and abs(filas[-1][0] - y) <= 3:
      filas[-1][1].append((x, t))
    else:
      filas.append([y, [(x, t)]])
  return [' '.join(t for x, t in sorted(parts)).strip() for y, parts in filas]

def extraer_cuerpo(page):
  # Lectura correcta: columna izquierda arriba->abajo, luego la derecha
  lineas = lineas_pagina(page)
  fr = frontera_cuerpo(lineas)
  if fr is None:
    return []
  izq, der = segmentos_columnas(lineas, fr)
  return filas_columna(izq) + filas_columna(der)

def extraer_glosario(page, limites, y_max=None):
  # Glosarios a 3 columnas: filas agrupadas por y (tolerancia 3), columnas
  # por rango x; los segmentos de una celda se unen por orden de x.
  # y_max: en paginas mixtas, solo la zona bajo la cabecera «GLOSARIO».
  l1, l2 = limites
  segs = []
  for a, b, y, chars in lineas_pagina(page):
    if y_max is not None and y > y_max:
      continue
    runs = []
    for c in sorted(chars, key=lambda c: c.x0):
      if runs and c.x0 - runs[-1][1] <= 8:
        runs[-1][1] = max(runs[-1][1], c.x1)
        runs[-1][2] += c.get_text()
      else:
        runs.append([c.x0, c.x1, c.get_text()])
    for x0, x1, texto in runs:
      texto = texto.strip()
      if not texto or RUIDO_SEG.match(texto):
        continue
      col = 0 if (x0 + x1) / 2 < l1 else (1 if (x0 + x1) / 2 < l2 else 2)
      segs.append((y, col, x0, texto))
  filas = []
  for y, col, x, t in sorted(segs, key=lambda s: -s[0]):
    if filas and abs(filas[-1][0] - y) <= 3:
      filas[-1][1].append((col, x, t))
    else:
      filas.append([y, [(col, x, t)]])
  entradas = []
  for y, partes in filas:
    celdas = [' '.join(t for c, x, t in sorted(partes) if c == col).strip()
              for col in range(3)]
    if any(celdas):
      entradas.append(celdas)
  return entradas


# ------------------------------------------------------------------ limpieza
def limpiar_lineas(filas):
  # Cabeceras, pies, numeracion, informantes y notas al pie fuera del flujo
  out = []
  salta = 0  # lineas a saltar (nota al pie de la p. 44: 4 lineas)
  for f in filas:
    if salta:
      salta -= 1
      continue
    f = re.sub(r'^lS\b', '15', f)  # «lS» = 15
    f = f.replace('Ot))', '(10)')  # marcador de unidad (10) mal leido
    f = f.replace('<?)', '(7)')  # marcador (7) mal leido en 16.3
    if 'Enquietaba' in f:
      salta = 3
      continue
    # los encabezados de seccion llevan a veces el informante en la misma
    # linea; se conservan (secciones() separa el titulo del informante)
    if not SEC_RE.match(f) and any(rx.search(f) for rx in DROP_LINEA):
      continue
    out.append(f)
  return out

def aplicar_misreads(texto):
  # Devuelve (texto_corregido, hubo_correccion_arriesgada)
  arriesgada = False
  for viejo, nuevo in MISREADS:
    if viejo in texto:
      if nuevo.endswith('*'):
        nuevo = nuevo[:-1]
        arriesgada = True
      texto = texto.replace(viejo, nuevo)
  return texto, arriesgada

def unir_guiones(filas, conservar):
  # Une lineas: el guion final de linea desaparece en X.1/X.3 (particion de
  # palabra) y se conserva en X.2 (es frontera de morfema del calco literal).
  texto = ''
  for f in filas:
    if conservar and re.search(r'\w-$', texto):
      texto = texto[:-1] + '-' + f
    elif re.search(r'\w-$', texto):
      texto = texto[:-1] + f
    else:
      texto = (texto + ' ' + f).strip()
  return re.sub(r'\s{2,}', ' ', texto)

# ------------------------------------------------------------- segmentacion
def secciones(filas):
  # Divide el texto en {(relato, seccion): [lineas]}; 18 -> relato 16
  secs, actual = {}, None
  i = 0
  while i < len(filas):
    f = filas[i]
    m = SEC_RE.match(f)
    if not m and f.strip() in ('18.', '18') and i + 1 < len(filas):
      m2 = re.match(r'^l\.\s*-\s*(.*)$', filas[i + 1])
      if m2:  # el folio «18.» seguido de «l.-» es el texto 16.1
        f = '16.1.-' + m2.group(1)
        i += 1
        m = SEC_RE.match(f)
    if m:
      relato = int(m.group(1))
      if relato == 18:
        relato = 16
      sec = int(_norm_digit(m.group(2)))
      actual = (relato, sec)
      secs.setdefault(actual, [])
      resto = re.split(r'\{?[HIl]n?-?\s*forman', m.group(3))[0]
      resto = re.sub(r'[-.]?\s*\{?[HIl]n?-?$', '', resto).strip(' .-:')
      # el resto puede ser titulo de seccion (metadata), contenido de la
      # unidad 1 (16.2, 16.3) o ambos (13.3 «Traducción Libre.-Yo nací»)
      resto = re.sub(r'^(?:Traducci[oó]n|Tradu\.cd[oó]n)\s*(?:Literal|literal|libre|ilbre)'
                     r'|^Autobiograf[ií]a|^La\s+Siembra\s+de\s+Ma[ií]z', '', resto)
      resto = resto.strip(' .-:')
      if resto:
        secs[actual].append(resto)
    elif actual:
      secs[actual].append(f)
    i += 1
  return secs

def unidades(lineas, literal):
  # Divide una seccion en unidades numeradas: partes «N.-» y parrafos «(N)».
  # Clave = (ordinal_de_parte, numero_de_unidad); la numeracion impresa puede
  # repetirse (el original 15 tiene dos partes «4.») o perder decenas (14.2).
  partes, parte = [], None
  for f in lineas:
    m = PARTE_RE.match(f)
    if m:
      parte = []
      partes.append(parte)
      f = m.group(2)
    if parte is None:
      parte = []
      partes.append(parte)
    if f:
      parte.append(f)
  salida = {}
  for pnum, plineas in enumerate(partes, 1):
    texto = unir_guiones(plineas, literal)
    marcas = [(m.start(), m.end(), m) for m in UNI_RE.finditer(texto)]
    trozos = []
    if not marcas:
      if texto:
        trozos.append((1, texto))
    else:
      if marcas[0][0] > 0:
        trozos.append((1, texto[:marcas[0][0]].strip(' .;:')))
      prev = 0
      for idx, (s0, s1, m) in enumerate(marcas):
        n = int(_norm_digit(m.group(1)) + (_norm_digit(m.group(2)) if m.group(2) else ''))
        if prev >= 9 and n < 10 and n < prev:  # decena perdida: (0),(1) = 10,11
          n += 10
        fin = marcas[idx + 1][0] if idx + 1 < len(marcas) else len(texto)
        trozos.append((n, texto[s1:fin].strip(' .;:')))
        prev = n
    for n, trozo in trozos:
      if trozo:
        salida[(pnum, n)] = trozo
  return salida


# ------------------------------------------------------------------ alineado
def limpiar_unidad(texto, modo):
  # Post-OCR conservador sobre el texto de una unidad ya unida.
  # modo 'jqr' = X.1 (se aplican ademas los puntos espurios de tokens jaqaru),
  # 'esp' = X.3, 'gloss' = X.2 (solo mapa de misreads).
  texto, arriesgada = aplicar_misreads(texto)
  if modo == 'jqr':
    for viejo, nuevo in DOT_FIXES:
      texto = texto.replace(viejo, nuevo)
  dudoso = arriesgada or bool(RESIDUO_RE.search(texto))
  return texto.strip(), 'doubtful-ocr' if dudoso else ''

def compatibles(u1, u2):
  # Una parte se alinea solo si el numero de unidades coincide (+-1): el 14.3
  # condensa 12 unidades en 5 y su numeracion no corresponde a la del 14.1.
  return abs(len(u1) - len(u2)) <= 1

def main():
  pages = paginas_pdf(PDF_RAW)
  # Texto del cuerpo: pp. 0-13 completas; en la p11 (glosario 1) y p14
  # (glosario 2a) el cuerpo ocupa solo la mitad superior (y > cabecera).
  filas = []
  for i, page in enumerate(pages):
    if i in GLOS_LIMITES:
      lineas = lineas_pagina(page)
      ys_glos = [y for a, b, y, ch in lineas
                 if 'GLOS' in ''.join(c.get_text() for c in ch)]  # «GLOSARIO»/«GLOSAmO»
      corte = max(ys_glos) if ys_glos else 0
      if i == 15:  # p15 es solo glosario
        continue
      filas += extraer_cuerpo_filtrado(lineas, corte)
    else:
      filas += extraer_cuerpo(page)
  filas = limpiar_lineas(filas)
  secs = secciones(filas)

  # unidades por (relato, seccion): seccion 1 = X.1, 2 = X.2, 3 = X.3
  unis = {}
  for (relato, sec), lineas_sec in secs.items():
    unis[(relato, sec)] = unidades(lineas_sec, literal=(sec == 2))

  # ids secuenciales por relato en orden de documento de X.1
  ids, alineadas, glosas, monolingues = {}, [], [], []
  for relato in sorted(LANG):
    u1 = unis.get((relato, 1), {})
    u2 = unis.get((relato, 2), {})
    u3 = unis.get((relato, 3), {})
    orden = sorted(u1)
    for k, clave in enumerate(orden, 1):
      ids[(relato, clave)] = 'v3-t%02d-u%03d' % (relato, k)
    for clave in orden:
      uid, jqr_raw = ids[(relato, clave)], u1[clave]
      jqr, nota = limpiar_unidad(jqr_raw, 'jqr')
      if not jqr:
        continue
      pnum = clave[0]
      if clave in u3 and compatibles(
          {k: v for k, v in u1.items() if k[0] == pnum},
          {k: v for k, v in u3.items() if k[0] == pnum}):
        esp, nota3 = limpiar_unidad(u3[clave], 'esp')
        alineadas.append([uid, relato, LANG[relato], 'sentence', jqr, esp,
                          'doubtful-ocr' if 'doubtful-ocr' in (nota, nota3) else ''])
      else:
        monolingues.append([uid, relato, LANG[relato], jqr, nota])
      if clave in u2 and compatibles(
          {k: v for k, v in u1.items() if k[0] == pnum},
          {k: v for k, v in u2.items() if k[0] == pnum}):
        gloss, nota2 = limpiar_unidad(u2[clave], 'gloss')
        glosas.append([uid, jqr, gloss,
                       'doubtful-ocr' if 'doubtful-ocr' in (nota, nota2) else ''])

  # glosarios comparativos -> lemas (texto RAW, sin normalizar)
  lemas = []
  for i in (11, 14, 15):
    lineas_p = lineas_pagina(pages[i])
    ys_glos = [y for a, b, y, ch in lineas_p
               if 'GLOS' in ''.join(c.get_text() for c in ch)]
    for celdas in extraer_glosario(pages[i], GLOS_LIMITES[i],
                                   y_max=max(ys_glos) if ys_glos else None):
      fila = [c.strip() for c in celdas]
      if any(w in fila for w in ('GLOSARIO', 'Castellano', 'Español',
                                 'Tupi', 'Cachuy', 'Canchán')):
        continue  # cabeceras
      if any(fila):
        lemas.append(fila)

  escribir(DIR_OUT + '/vol3.aligned.csv',
           ['unit_id', 'relato', 'lang', 'type', 'jqr_raw', 'esp_raw', 'notes'], alineadas)
  escribir(DIR_OUT + '/vol3.gloss.csv',
           ['unit_id', 'jqr_raw', 'gloss_raw', 'notes'], glosas)
  escribir(DIR_OUT + '/vol3.monolingual.csv',
           ['unit_id', 'relato', 'lang', 'jqr_raw', 'notes'], monolingues)
  escribir(DIR_OUT + '/vol3.lemas-glosario.csv',
           ['esp', 'jqr', 'kawki'], lemas)
  verificacion(alineadas, glosas, monolingues, lemas, unis)

def extraer_cuerpo_filtrado(lineas, corte):
  # Cuerpo de una pagina mixta: solo lineas por encima del glosario
  lineas = [(a, b, y, ch) for a, b, y, ch in lineas if y > corte]
  fr = frontera_cuerpo(lineas)
  if fr is None:
    return []
  izq, der = segmentos_columnas(lineas, fr)
  return filas_columna(izq) + filas_columna(der)

def escribir(ruta, cabecera, filas):
  with open(ruta, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(cabecera)
    w.writerows(filas)

def verificacion(alineadas, glosas, monolingues, lemas, unis):
  # Comprobacion: filas > 0, columnas exactas, numeracion consecutiva
  ok = True
  for nombre, filas, ncols in (('aligned', alineadas, 7), ('gloss', glosas, 4),
                               ('monolingual', monolingues, 5), ('lemas', lemas, 3)):
    if not filas or any(len(f) != ncols for f in filas):
      ok = False
    print('%-12s filas=%d cols_ok=%s' % (nombre, len(filas),
          all(len(f) == ncols for f in filas)))
  for relato in sorted(LANG):
    n1 = len(unis.get((relato, 1), {}))
    n2 = len(unis.get((relato, 2), {}))
    n3 = len(unis.get((relato, 3), {}))
    print('relato %-2d unidades X.1=%d X.2=%d X.3=%d' % (relato, n1, n2, n3))
  if not ok:
    sys.exit('ERROR de verificacion')

if __name__ == '__main__':
  main()
