# -*- coding: utf-8 -*-
"""Extracción y alineación del Volumen 2 de Farfán, *Textos del Haqe-aru o Kawki*.

Pipeline (ejecutar desde la raíz del repo con ``python -I scripts/farfan_vol2.py``):

1. PDF crudo -> caracteres con coordenadas (pdfminer, nivel LTChar).
2. Reconstrucción del orden de lectura: la revista es a DOS columnas y la capa
   OCR revuelve fragmentos (incluso une columnas en una misma "línea"), por lo
   que se reconstruye por carácter: umbral de columna por página, filas por
   coordenada Y, orden X dentro de fila. Columna izquierda antes que derecha.
3. Post-OCR conservador: cabeceras/folios/ruido de margen fuera, notas al pie
   y nota editorial reubicadas en un apartado, guiones de partición unidos
   (solo .1/.3; en .2 los guiones son morfémicos y se conservan), misreads
   documentados corregidos. Lo dudoso se marca ``doubtful-ocr``.
4. Segmentación por relato (8-12) y sección (.1/.2/.3), sub-relatos numerados
   (relatos 10 y 12) y unidades numeradas ``(N)``; alineación .1<->.3, .1<->.2.

Salidas (UTF-8 sin BOM) en data/processed/farfan-textos/:
  vol2.aligned.csv       .1<->.3   (unit_id,relato,lang,type,jqr_raw,esp_raw,notes)
  vol2.gloss.csv         .1<->.2   (unit_id,jqr_raw,gloss_raw,notes)
  vol2.monolingual.csv   .1 sin .3 (unit_id,relato,lang,jqr_raw,notes)
  vol2.footnotes.txt     notas al pie, nota editorial, informantes, traducción
                         libre no etiquetada del texto 9 y otros descartes.
"""
import csv
import re
import sys
from collections import Counter

from pdfminer.high_level import extract_pages
from pdfminer.layout import LTChar, LTTextContainer

PDF = "data/raw/farfan-textos-haqe-aru-kawki-2.pdf"
DIR_SALIDA = "data/processed/farfan-textos"
F_ALIGNED = f"{DIR_SALIDA}/vol2.aligned.csv"
F_GLOSS = f"{DIR_SALIDA}/vol2.gloss.csv"
F_MONO = f"{DIR_SALIDA}/vol2.monolingual.csv"
F_NOTAS = f"{DIR_SALIDA}/vol2.footnotes.txt"

# Orden documental de las cabeceras de sección tal como aparecen en el volumen.
SECCIONES_ESPERADAS = [(8, 1), (8, 2), (8, 3), (9, 1), (9, 2),
                       (10, 1), (10, 2), (10, 3), (11, 1), (11, 2), (11, 3),
                       (12, 1), (12, 2), (12, 3)]

# Líneas de título/informante que siguen a cada cabecera X.1 y deben descartarse
# del texto (se guardan en el apartado de notas): nº de líneas + subcadena
# esperada en cada una, para verificar contra el PDF.
INFORMANTE_TRAS_CABECERA = {
    (8, 1): [("Iturrtzaga",)],
    (9, 1): [("Ruperto",), ("pi)",)],
    (10, 1): [("Veqa",)],
    (11, 1): [("Apolonio",), ("sal",)],
    (12, 1): [("Evangelista",)],
}

# Notas al pie del editor intercaladas por el OCR: (patrón de inicio, nº de
# líneas que consume). Todas están documentadas en docs/farfan/inventory-vol2.md.
NOTAS_PIE = [
    (r"En el mes de Mayo", 2),          # texto 8, n.1 (impresa en p. 63)
    (r"En el sufijo plural", 1),        # texto 8, n.2
    (r"Uno o m[áa]s\. Duda", 1),        # texto 8, n.3
    (r"Uksa, agua con ma[íi]z", 1),     # texto 8, n.4
    (r"Halsrutha, forma variante", 1),  # texto 10, n.1
    (r"Muya, pasto cercado", 1),        # texto 10, n.2
    (r"El biograliado", 3),             # texto 11, n.1
    (r"Mujer agraciada", 1),            # texto 12, n.1
]
# Nota editorial sin número dentro de 9.1 (p. 63, visible en el escaneo).
NOTA_EDITORIAL = r"\(Las cosmil\.|Las costumbres comienzan"

# Misreads documentados (inventory-vol2.md §Calidad OCR + verificados contra el
# escaneo o contra la sección paralela). Sustitución literal.
MISREADS = [
    ("I::\"w::aqa", "Iwaqa"),        # 8.1(1), lectura real confirmada en inventario
    ("WCi", "wa"),                  # 8.1(1), "mucht'ktan-WCi" -> mucht'ktanwa
    ("NcEOtros", "Nosotros"),       # 8.2, inicio de unidad
    ("Dsspués", "Después"),
    ("D3spués", "Después"),
    ("DEspués", "Después"),
    ("Ds sde", "Desde"),
    ("Eolo", "solo"),               # 11.3(23), "me quedé Eolo"
    ("mÚIió", "murió"),             # 11.3(23)
    ("lIevóme", "llevóme"),         # 11.2(18)
    ("tomarón", "tomaron"),         # 10.3(4)
    ("escogierori", "escogieron"),  # 11.3(20)
    ("exanlina", "examina"),        # 10.3(5), "exanlina-ron"
    ("€'n'", "en"),                 # 11.3(25), apóstrofo con ruido
    ("man. atha", "manatha"),       # 9.1(1), confirmado en el escaneo
    ("hayllatkat-f", "hayllatkat"),  # 12.1(4), marca de nota al pie pegada
]
# Ordinales: el signo º se leyó como 9 o como comilla (verificado contra la
# traducción libre: Segundo/Tercer/Quinto/Primer Año).
ORDINALES = [
    ("29 Año", "2º Año"), ("39 Año", "3º Año"), ("59 Año", "5º Año"),
    ("19 Año", "1º Año"), ("2\" Añina", "2º Añina"), ("3\" Añunkin", "3º Añunkin"),
    ("i\" Año", "1º Año"), ("5\" Añu", "5º Añu"),
]
# Puntos intrapalabra: lista blanca documentada (vocal 'a' leída como punto).
# El resto de puntos intrapalabra se une con regla general y se marca dudoso.
PUNTOS_BLANCO = [
    ("tatan.nqa", "tatanqa"), ("maman.a", "mamana"),
    ("hak.kuna", "haqkuna"), ("k'ik.kuna", "k'ikuna"),
    ("Tatan . nqa", "Tatanqa"), ("maman . nqa", "mamana"),  # variantes con espacio
]
RE_PUNTO_INTRAPALABRA = re.compile(r"(?<=[a-záéíóúñ])\.(?=[a-záéíóúñ])")
# Superíndices de nota al pie pegados a palabra ("uktqkiwa;3", "uksapha4").
RE_SUPERINDICE = re.compile(r"(?<=[a-záéíóúñ';,])\d(?=[ '\s.,;)])")
# Ruido: rayas/guiones repetidos, comillas repetidas, guion suelto entre espacios.
RE_RAYAS = re.compile(r"[-=]{2,}")
RE_COMILLAS = re.compile(r"'{3,}")
RE_GUION_SUELTO = re.compile(r"\s-\s")

# ---------------------------------------------------------------- extracción

# Cabeceras de la revista que ocupan lo alto de la página (hay que excluirlas
# del cálculo del umbral de columna porque invaden el hueco central). El OCR
# mete espacios dobles, por eso los patrones usan \s+.
RE_CABECERA = re.compile(
    r"MUSEO\s+NACIONAL|TEXTOS\s+DEL\s+HAQE|DEL\s+HAQE.?ARU\s+O"
    r"|OJ\(AWKI|KA\s?WK[Il]\W*$")


def iterar_chars(elemento):
  """Genera todos los LTChar de un elemento de layout (búsqueda recursiva)."""
  if isinstance(elemento, LTChar):
    yield elemento
    return
  try:
    for sub in elemento:
      yield from iterar_chars(sub)
  except TypeError:
    pass


def umbral_columna(pagina):
  """Umbral X que separa las dos columnas de una página.

  Se calcula con las cajas de las líneas del propio OCR, excluyendo las líneas
  "fusionadas" que atraviesan ambas columnas (la capa OCR las emite a veces):
  L1 = borde derecho de líneas claramente de la izquierda, R0 = borde
  izquierdo de líneas claramente de la derecha; el umbral es el punto medio.
  """
  ancho = pagina.width
  l1, r0 = 0, ancho
  for el in pagina:
    if not isinstance(el, LTTextContainer):
      continue
    for ln in el:
      if not hasattr(ln, "x0") or not ln.get_text().strip():
        continue
      if RE_CABECERA.search(ln.get_text()):
        continue  # cabecera de revista: cruza el hueco central
      if ln.x0 < 0.35 * ancho and ln.x1 < 0.6 * ancho:
        l1 = max(l1, ln.x1)
      elif ln.x1 > 0.75 * ancho and ln.x0 > 0.45 * ancho:
        r0 = min(r0, ln.x0)
  return (l1 + r0) / 2 if r0 > l1 else ancho / 2


def lineas_de_pagina(pagina, num_pag):
  """Reconstruye las líneas de una página a partir de caracteres.

  La capa OCR no respeta columnas ni orden de lectura (incluso emite líneas
  que atraviesan ambas columnas); se clasifica cada carácter por umbral de
  columna (calculado por página) y se agrupa por filas (coordenada Y).
  Devuelve [(col, y, texto)] con col 'i'/'d', de arriba abajo por columna.
  """
  chars = [c for c in iterar_chars(pagina) if c.x0 >= 40]  # ruido de margen
  if not chars:
    return []
  umbral = umbral_columna(pagina)
  cols = {"i": [], "d": []}
  for c in chars:
    cols["i" if c.x0 < umbral else "d"].append(c)
  lineas = []
  for col in ("i", "d"):
    resto = sorted(cols[col], key=lambda c: -c.y0)
    while resto:
      ancla = resto[0].y0
      fila, sobran = [], []
      for c in resto:  # ventana de 5pt: el paso de línea es ~12pt
        (fila if c.y0 > ancla - 5 else sobran).append(c)
      resto = sobran
      fila.sort(key=lambda c: c.x0)
      texto, previo = "", None
      for c in fila:
        t = c.get_text()
        if previo is not None and t != " " and c.x0 - previo > 2:
          texto += " "  # hueco entre fragmentos sin carácter de espacio
        texto += t
        previo = c.x1
      texto = re.sub(r"\s+", " ", texto).strip()
      if texto:
        # filas basura de <=2 caracteres (chars con Y errónea de la capa OCR):
        # se fusionan con la fila anterior si están a <8pt, si no se dejan
        if (len(texto) <= 2 and lineas and lineas[-1]["col"] == col
            and lineas[-1]["y"] - ancla < 8):
          lineas[-1]["texto"] = (lineas[-1]["texto"] + " " + texto).strip()
        else:
          lineas.append({"pag": num_pag, "col": col, "y": ancla, "texto": texto})
  return lineas


def reconstruir_pdf():
  """Devuelve la lista global de líneas en orden de lectura del documento."""
  lineas = []
  for num, pagina in enumerate(extract_pages(PDF), start=1):
    # lineas_de_pagina ya devuelve primero la columna izquierda, luego la derecha
    lineas.extend(lineas_de_pagina(pagina, num))
  return lineas

# ------------------------------------------------------------------- filtros

RE_CONTINUARA = re.compile(r"^\W*\(Continua(?:rá|ci[óo]n)\)\W*$")


def es_folio(linea):
  """Folios sueltos de la cabecera de página ("62", "lS4"=64, "63 :", "6G"=66)."""
  if linea["y"] <= 640:
    return False
  nucleo = linea["texto"].strip(" \t:.'\"-")
  return 1 <= len(nucleo) <= 3 and any(ch.isdigit() for ch in nucleo)


def es_ruido(linea):
  """Cabeceras de revista, folios sueltos y marcas editoriales.

  La banda superior de la página (y>640) solo contiene cabecera, folio y
  fragmentos de cabecera partidos entre columnas: todo lo que ahí no tenga
  minúsculas es ruido (el texto de los relatos siempre las tiene).
  """
  t = linea["texto"]
  if linea["y"] > 640 and not re.search(r"[a-záéíóúñ]", t):
    return True
  return es_folio(linea) or bool(RE_CABECERA.search(t)
                                  or RE_CONTINUARA.match(t))


def extraer_notas_pie(lineas):
  """Saca las notas al pie (y la nota editorial) del flujo.

  Devuelve (flujo_sin_notas, notas). Cada nota consume su nº de líneas propio
  porque el OCR las intercala en bloques consecutivos.
  """
  flujo, notas, i = [], [], 0
  while i < len(lineas):
    t = lineas[i]["texto"]
    consumidas = 0
    for patron, n in NOTAS_PIE:
      if re.search(patron, t):
        notas.extend(l["texto"] for l in lineas[i:i + n])
        consumidas = n
        break
    if not consumidas and re.search(NOTA_EDITORIAL, t):
      notas.append(t)
      consumidas = 1
    if not consumidas:
      flujo.append(lineas[i])
    i += max(consumidas, 1)
  return flujo, notas

# ------------------------------------------------------------- segmentación

RE_CABECERA_SECCION = re.compile(r"(\d{1,2})\s*[,.:;]\s*(\d)\s*[.,:-]")
MAPA_DIGITOS = {"l": "1", "I": "1", "O": "0", "o": "0", "G": "0", "S": "5"}


def normalizar_digitos(cadena):
  """Mapea misreads de dígito (l->1, O/G->0, S->5) conservando la longitud."""
  return "".join(MAPA_DIGITOS.get(ch, ch) for ch in cadena)


def dividir_secciones(lineas):
  """Corta el flujo por cabeceras de sección.

  Devuelve ({(relato, seccion): [lineas]}, nº de cabeceras detectadas). En las
  secciones .2/.3 el texto de la unidad 1 empieza en la propia línea de
  cabecera, así que se conserva lo que sigue al marcador; las cabeceras .1
  (título + informante) se descartan y sus líneas de informante se consumen
  después (ver procesar_informantes).
  """
  secciones, idx, actual = {}, 0, None
  for linea in lineas:
    esperada = (SECCIONES_ESPERADAS[idx] if idx < len(SECCIONES_ESPERADAS)
                else None)
    cab = None
    if esperada:
      limpio = normalizar_digitos(linea["texto"].lstrip("'\":;,. "))
      # el patrón puede venir precedido de ruido de OCR (p.ej. "s,eu- lG.2.");
      # se acepta si arranca dentro de los primeros 15 caracteres
      m = RE_CABECERA_SECCION.search(limpio)
      if m and m.start() <= 15 and (int(m.group(1)), int(m.group(2))) == esperada:
        cab = esperada
      elif esperada == (12, 1) and re.match(r"^12\b", limpio):
        # el título del 12.1 se perdió en el OCR: la cabecera es el número "12"
        cab = esperada
    if cab:
      actual = cab
      secciones[actual] = []
      idx += 1
      if actual[1] != 1:  # en .2/.3 la unidad 1 empieza en la línea de cabecera
        resto = normalizar_digitos(linea["texto"])
        m = RE_CABECERA_SECCION.search(resto)
        if m:
          trozo = linea["texto"][m.end():].strip(" -:;.,")
          if trozo:
            secciones[actual].append(dict(linea, texto=trozo))
      continue
    if actual is not None:
      secciones[actual].append(linea)
  return secciones, idx


def procesar_informantes(secciones):
  """Descarta las primeras líneas de título/informante tras cada cabecera .1.

  Devuelve la lista de líneas descartadas (van al apartado de notas)."""
  descartadas = []
  for clave, esperados in INFORMANTE_TRAS_CABECERA.items():
    if clave not in secciones:
      print(f"AVISO: sección {clave} no encontrada", file=sys.stderr)
      continue
    bloque = secciones[clave][:len(esperados)]
    for linea, (subcadena,) in zip(bloque, esperados):
      if subcadena not in linea["texto"]:
        print(f"AVISO: informante inesperado en {clave}: {linea['texto']!r}",
              file=sys.stderr)
      descartadas.append(linea["texto"])
    secciones[clave] = secciones[clave][len(esperados):]
  return descartadas


RE_SUBRELATO = re.compile(r"^\W*([0-9lIS])\s*[,.]")


def dividir_subrelatos(lineas_seccion):
  """Divide una sección en sub-relatos numerados ("2.", "3."... al inicio de
  línea; los relatos 10 y 12 traen varios). Devuelve {num_sub: [líneas]}."""
  subs = {1: []}
  actual = 1
  for linea in lineas_seccion:
    m = RE_SUBRELATO.match(normalizar_digitos(linea["texto"]))
    if m:
      actual = int(m.group(1))
      subs.setdefault(actual, [])
      # el texto de la unidad 1 sigue en la misma línea tras el marcador
      resto = re.sub(r"^\W*[0-9lIS]\s*[,.]\s*", "", linea["texto"], count=1)
      linea = dict(linea, texto=resto)
    subs.setdefault(actual, []).append(linea)
  return subs


RE_UNIDAD = re.compile(r"\((\w{1,3})\)")

# Marcadores de unidad garbleados por el OCR que la regla general no ve
# (verificados contra el escaneo/paralelas); se corrigen ANTES de dividir.
MARCADORES_BLANCO = [
    ("utautha/8)", "utautha (8)"),  # 10.1(7): "(8)" leído como "/8)"
    (";O 1)", "(11)"),              # 12.3(10): "(11)" leído como ";O 1)"
]


def dividir_unidades(lineas_sub):
  """Divide un sub-relato en unidades numeradas "(N)".

  Heurística conservadora: el número esperado es anterior+1; se acepta el
  marcador si coincide, o si coincide con su dígito de unidades (OCR que cae
  el primer dígito, p.ej. "(1)" por "(11)"), marcándolo dudoso. Los demás
  paréntesis ("(así)", "(un)"...) son texto y no cortan unidad.
  Devuelve ({num_unidad: [trozos]}, [unidades_renumeradas]).
  """
  unidades, dudosos = {}, []
  actual = 1
  for linea in lineas_sub:
    texto = linea["texto"]
    for mal, bien in MARCADORES_BLANCO:
      texto = texto.replace(mal, bien)
    trozos, pos = [], 0
    for m in RE_UNIDAD.finditer(normalizar_digitos(texto)):
      crudo = texto[m.start():m.end()]
      if not re.fullmatch(r"\(\d+\)", normalizar_digitos(crudo).replace(" ", "")):
        continue  # paréntesis del texto, no marcador de unidad
      trozos.append(texto[pos:m.start()])
      trozos.append(crudo)
      pos = m.end()
    trozos.append(texto[pos:])
    for trozo in trozos:
      m = RE_UNIDAD.fullmatch(normalizar_digitos(trozo.strip()).replace(" ", ""))
      if m:
        n = int(m.group(1))
        esperado = actual + 1
        if n == esperado:
          actual = esperado
        elif n == esperado % 10 and esperado >= 10:
          actual = esperado  # "(1)" por "(11)": dígito de unidades conservado
          dudosos.append(actual)
          continue
        else:
          unidades.setdefault(actual, []).append(trozo)  # no era marcador
          continue
      elif trozo.strip():
        unidades.setdefault(actual, []).append(trozo.strip())
  return unidades, dudosos

# ------------------------------------------------------------------ limpieza

def unir_hiphenes(trozos, seccion):
  """Une los trozos de una unidad en un solo texto.

  Guiones de partición de línea: se unen sin guion en .1/.3. En .2 NO se
  unen porque sus guiones son glosas morfémicas ("pueblo-mío") y al final de
  línea no se puede distinguir partición de guion morfémico; se dejan visibles
  (regla 2 del inventario).
  """
  salida = []
  for trozo in trozos:
    t = trozo if isinstance(trozo, str) else trozo["texto"]
    if (seccion != 2 and salida
        and re.search(r"[A-Za-zÁÉÍÓÚÑáéíóúñ]-$", salida[-1])
        and re.match(r"^-?\s*[A-Za-zÁÉÍÓÚÑáéíóúñ]", t)):
      salida[-1] = re.sub(r"-$", "", salida[-1]) + re.sub(r"^-\s*", "", t)
    else:
      salida.append(t)
  return " ".join(salida)


def limpiar(texto):
  """Post-OCR conservador sobre el texto de una unidad.
  Devuelve (texto_limpio, es_dudoso)."""
  dudoso = False
  texto = re.sub(r"\s+", " ", texto).strip()
  texto = re.sub(r"^[\s,.;:·]+", "", texto)
  for mal, bien in MISREADS:
    texto = texto.replace(mal, bien)
  for mal, bien in ORDINALES:
    texto = texto.replace(mal, bien)
  texto = RE_SUPERINDICE.sub("", texto)
  for mal, bien in PUNTOS_BLANCO:
    texto = texto.replace(mal, bien)
  if RE_PUNTO_INTRAPALABRA.search(texto):
    def quita_punto(m):
      # "a.m." es abreviación real, no misread
      return m.group(0) if texto[m.start() - 1:m.end() + 1] == "a.m" else ""
    texto = RE_PUNTO_INTRAPALABRA.sub(quita_punto, texto)
    dudoso = True
  texto = re.sub(r"\buk\.(?= [a-záéíóúñ])", "uka", texto)  # "uk. hama"->"uka hama"
  texto = RE_RAYAS.sub("-", texto)
  texto = RE_COMILLAS.sub("'", texto)
  texto = RE_GUION_SUELTO.sub(" ", texto)
  texto = re.sub(r"\s+([.,;:])", r"\1", texto)
  texto = re.sub(r"\s+", " ", texto).strip()
  return texto, dudoso

# ---------------------------------------------------------------------- main

def main():
  lineas = reconstruir_pdf()
  total_lineas = len(lineas)
  lineas = [l for l in lineas if not es_ruido(l)]
  lineas, notas_pie = extraer_notas_pie(lineas)

  # La columna derecha de la p. 63 (impresa) trae una traducción libre del
  # texto 9 SIN etiqueta "9.3" (verificado en el escaneo); su numeración no
  # coincide con la de 9.1, así que se aparta y documenta, no se alinea.
  trad_libre_9 = [l for l in lineas if l["pag"] == 3 and l["col"] == "d"
                  and l["y"] > 326]
  lineas = [l for l in lineas if l not in trad_libre_9]

  secciones, n_cabeceras = dividir_secciones(lineas)
  if n_cabeceras != len(SECCIONES_ESPERADAS):
    print(f"AVISO: cabeceras detectadas {n_cabeceras}/{len(SECCIONES_ESPERADAS)}",
          file=sys.stderr)
  informantes = procesar_informantes(secciones)

  # Parsear todo: secciones -> sub-relatos -> unidades.
  datos = {}  # (relato, seccion) -> {num_sub -> {num_unidad -> [trozos]}}
  dudosos_marca = set()  # (relato, seccion, sub, unidad) renumerada por OCR
  for clave, lineas_sec in sorted(secciones.items()):
    datos[clave] = {}
    for num_sub, lineas_sub in dividir_subrelatos(lineas_sec).items():
      unidades, dudosos = dividir_unidades(lineas_sub)
      datos[clave][num_sub] = unidades
      for u in dudosos:
        dudosos_marca.add((clave[0], clave[1], num_sub, u))

  # Numeración secuencial de unidades por relato (a través de sub-relatos),
  # tomando como referencia la sección .1.
  ids = {}
  for relato in sorted({k[0] for k in datos}):
    n = 0
    for num_sub in sorted(datos.get((relato, 1), {})):
      for num_u in sorted(datos[(relato, 1)][num_sub]):
        n += 1
        ids[(relato, num_sub, num_u)] = n

  def texto_unidad(relato, seccion, sub, unidad):
    """(texto_limpio, dudoso) de una unidad; None si la unidad no existe."""
    unidades = datos.get((relato, seccion), {}).get(sub, {})
    if unidad not in unidades:
      return None
    limpio, dudoso = limpiar(unir_hiphenes(unidades[unidad], seccion))
    if (relato, seccion, sub, unidad) in dudosos_marca:
      dudoso = True
    return limpio, dudoso

  alineados, glosas, monolinguales = [], [], []
  for relato in sorted({k[0] for k in datos}):
    for num_sub in sorted(datos.get((relato, 1), {})):
      for num_u in sorted(datos[(relato, 1)][num_sub]):
        uid = (f"v2-t{relato:02d}-u{ids[(relato, num_sub, num_u)]:03d}")
        jqr, dj = texto_unidad(relato, 1, num_sub, num_u)
        esp = texto_unidad(relato, 3, num_sub, num_u)
        glosa = texto_unidad(relato, 2, num_sub, num_u)
        if esp is not None:
          alineados.append([uid, str(relato), "jqr", "sentence", jqr, esp[0],
                            "doubtful-ocr" if (dj or esp[1]) else ""])
        else:
          # sin N.3: todo el texto 9, o unidades que la traducción no trae
          monolinguales.append([uid, str(relato), "jqr", jqr,
                                "doubtful-ocr" if dj else ""])
        if glosa is not None:
          glosas.append([uid, jqr, glosa[0],
                         "doubtful-ocr" if (dj or glosa[1]) else ""])

  # Aviso de unidades .3 sin par en .1 (no caben en monolingual: no son jaqaru).
  huerfanas_3 = []
  for (relato, seccion) in datos:
    if seccion != 3:
      continue
    for num_sub in datos[(relato, seccion)]:
      for num_u in datos[(relato, seccion)][num_sub]:
        if num_u not in datos.get((relato, 1), {}).get(num_sub, {}):
          huerfanas_3.append((relato, num_sub, num_u))
  if huerfanas_3:
    print(f"AVISO: unidades .3 sin par en .1: {huerfanas_3}", file=sys.stderr)

  # ---------------------------------------------------------------- escribir
  def escribir_csv(ruta, cabecera, filas):
    with open(ruta, "w", newline="", encoding="utf-8") as f:
      w = csv.writer(f)
      w.writerow(cabecera)
      w.writerows(filas)

  escribir_csv(F_ALIGNED, ["unit_id", "relato", "lang", "type", "jqr_raw",
                           "esp_raw", "notes"], alineados)
  escribir_csv(F_GLOSS, ["unit_id", "jqr_raw", "gloss_raw", "notes"], glosas)
  escribir_csv(F_MONO, ["unit_id", "relato", "lang", "jqr_raw", "notes"],
               monolinguales)

  with open(F_NOTAS, "w", encoding="utf-8") as f:
    f.write("# Notas al pie y material editorial apartado del flujo de texto\n")
    f.write("# (extraído de la capa OCR del PDF; ver docs/farfan/extraction-vol2.md)\n\n")
    f.write("## Notas al pie del editor (intercaladas por el OCR)\n")
    for n in notas_pie:
      f.write("- " + n + "\n")
    f.write("\n## Informantes (líneas de cabecera descartadas)\n")
    for n in informantes:
      f.write("- " + n + "\n")
    f.write("\n## Traducción libre NO etiquetada del texto 9 "
            "(p. 63, columna derecha; sin cabecera «9.3» en el impreso)\n")
    for l in sorted(trad_libre_9, key=lambda x: -x["y"]):
      f.write(l["texto"] + "\n")

  # ------------------------------------------------------------- verificación
  assert len(alineados) > 0 and len(glosas) > 0 and len(monolinguales) > 0
  for filas, ncol in ((alineados, 7), (glosas, 4), (monolinguales, 5)):
    assert all(len(f) == ncol for f in filas), "columnas incompletas"
  for filas in (alineados, glosas, monolinguales):
    assert len({f[0] for f in filas}) == len(filas), "unit_id duplicado"

  print(f"líneas reconstruidas: {total_lineas}")
  print(f"pares .1<->.3 (aligned): {len(alineados)}")
  print(f"pares .1<->.2 (gloss):   {len(glosas)}")
  print(f"monolingual (.1 sin .3): {len(monolinguales)}")
  por_relato = Counter(f[1] for f in alineados)
  print("pares aligned por relato:", dict(sorted(por_relato.items(),
                                                 key=lambda x: int(x[0]))))
  print("unidades renumeradas por OCR (dudosas):", len(dudosos_marca))
  print("notas al pie extraídas:", len(notas_pie))


if __name__ == "__main__":
  main()
