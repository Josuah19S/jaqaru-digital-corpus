# Extrae, limpia (post-OCR conservador) y alinea por oraciones el vol. 1 de
# Farfán, «Textos del Haqe-aru o Kawki» (Revista del Museo Nacional, t. XXI,
# pp. 77-91; ver docs/farfan/inventory-vol1.md).
# Uso (desde la raíz del repo):  python -I scripts/farfan_vol1.py
# Escribe, en data/processed/farfan-textos/:
#   vol1.aligned.csv       X.1 (jaqaru) <-> X.3 (traducción libre)
#   vol1.gloss.csv         X.1 (jaqaru) <-> X.2 (traducción literal)
#   vol1.monolingual.csv   unidades X.1 sin ningún par

import csv
import re
import sys
from pathlib import Path

from pdfminer.converter import PDFPageAggregator
from pdfminer.high_level import extract_text
from pdfminer.layout import LAParams, LTTextContainer, LTTextLine
from pdfminer.pdfinterp import PDFPageInterpreter, PDFResourceManager
from pdfminer.pdfpage import PDFPage

PDF = Path("data/raw/farfan-textos-haqe-aru-kawki-1.pdf")
SALIDA = Path("data/processed/farfan-textos")

# La revista es a dos columnas y la capa de texto (OCR antiguo) viene desordenada
# en estas páginas. Se re-extraen agrupando las líneas por columna (layout-aware);
# el resto usa la extracción plana, verificada página por página: solo se aplica
# la re-extracción donde la plana tiene defectos comprobados.
PAGINAS_COLUMNAS = {1, 6, 8, 9}  # índices 0-based -> pp. 78, 83, 85 y 86

# Variedad según el inventario (Tupe=jaqaru; relatos 2-3 por determinar)
LENGUA = {1: "jqr", 2: "undetermined", 3: "undetermined",
          4: "jqr", 5: "jqr", 6: "jqr", 7: "jqr"}

# Encabezados de sección corruptos por el OCR: (patrón, forma normalizada).
# Todos los encabezados reales quedan como «N.M.-» al inicio de línea.
ENCABEZADOS = [
  (r"1\s*\.\s*2\s*\.\s*-\s*Traducci[oó]n\s+IHeral", "1.2.-Traducción literal"),
  (r"1\s*\.\s*3\s*\.\s*-\s*Traducci[oó]n\s+Libre", "1.3.-Traducción Libre"),
  (r"2\s*\.\s*l\s*\.\s*-", "2.1.-"),
  (r"2\s*\.\s*S\s*\.\s*-\s*Traducci[oó]n\s+Libre", "2.3.-Traducción Libre"),
  (r"S\s*\.\s*l\s*\.\s*-", "3.1.-"),
  (r"3\s*\.\s*3\s*\.\s*-'-Traducci[oó]n", "3.3.-Traducción"),
  (r"4\s*\.\s*l\s*\.\s*-", "4.1.-"),
  (r"4\s*\.\s*\.\s*3\s*\.\s*-\s*Traducci[oó]n\s+libr::l", "4.3.-Traducción libre"),
  (r"5\s*\.\s*1\s*_\s*-", "5.1.-"),
  (r"5\s*\.\s*3\s*\.\s*-", "5.3.-"),
  (r"6\s*\.\s*l\s*\.\s*-", "6.1.-"),
  # el encabezado de 6.2 se perdió en el OCR: del «6.2.-Traducción literal»
  # original solo quedó un «6.» suelto, pegado además al final de una línea de
  # la columna izquierda de la p. 85 (colisión de coordenada y). Se elimina ese
  # resto y se reinyecta el encabezado justo antes del inicio real de la
  # sección 6.2 (la columna derecha de la p. 85).
  (r"(?m)(?<=\s)6\s*\.\s*$", ""),
  (r"(?m)^(Antes\s+la-zorra-washwa-co\w{2})", r"6.2.-Traducción literal\n\1"),
  (r"7\s*\.\s*l\s*\.\s*-", "7.1.-"),
  (r"7\s*\.\s*2\s*\.\s*-\s*Tra\s+ducci[oó]n\s+iiterai", "7.2.-Traducción literal"),
  (r"7\s*\.\s*3\s*\.\s*-Trad\.ucci[oó]n", "7.3.-Traducción"),
]

# Título + informante que sigue al encabezado X.1 (metadato: se elimina).
# El bloque «(Infor-…» ya se quitó antes con la regla global de informantes;
# aquí queda solo el título y restos como «mants: …)».
TITULOS_X1 = {
  # «La» quedó sola al inicio: «fa Zorra» se fue a la otra columna (p. 78)
  1: r"^\s*La\s*(?:fa\s+Zorra\s*)?",
  2: r"^\s*El\s+C[oó]ndor\s+y\s+el\s+Zorro\.\s*-\s*",
  3: r"^\s*El\s+Cuye\s+y\s+el\s+Zorro\.\s*-\s*",
  4: r"^\s*El\s+C[oó]ndor\s+y\s+el\s+Zorro\.\s*-\s*",
  5: r"^\s*El\s+Cuye\s+y\s+la\s+V[ií]e[ij]a\.\s*-\s*",
  6: r"^\s*La\s+Zorra\s+y\s+la\s+Washwa\.\s*-\s*",
  7: r"^\s*Autobiograf[ií]a[\s.]*-+\s*",
}
RESTO_INFORMANTE = r"^\s*m\w{2,5}[ts]\s*:?\s*[\s\S]*?\)"  # «mants: Vicente Casanova)»
# «(Infor-…mante: …)»: exige la palabra informante cerca y un tope de longitud
# para que el paréntesis de cierre no se busque a través de media página cuando
# el OCR partió el bloque entre columnas
INFORMANTE_GLOBAL = r"\(?\s*[CI]?[Ii]nfor[\s\S]{0,12}?m\w{2,5}[ts]e?\s*:?\s*[\s\S]{0,80}?\)"

# Notas al pie lingüísticas de Farfán (metadatos del editor, no texto del relato):
# (patrón de la línea inicial, patrón de la línea final o None si es de una línea).
NOTAS_PIE = [
  (r"^1\s*\.\s*Phoqyarqayrintakye", None),                         # p. 78
  (r"^l\s*\.\s*-\s*Algunos\s+informantes", r"debido\s+a\s+esta\s+causa"),  # p. 81
  (r"^l\s*\.\s*qa,\s*es\s+una", r"^nado\.$"),                       # p. 85, nota 1
  (r"^2\s*\.\s*Kha", None),                                        # p. 85, notas 2 y 3
  (r"^l\s*\.\s*\"Sab[ií]a\s+dar\s+patada\"", None),                 # p. 84
  (r"^l\s*\.\s*Sacar\s+con\s+las\s+manos", None),                  # p. 87
]

# Misreads del español documentados en el inventario (secciones X.2/X.3).
MISREADS = [
  (r"naciBron", "nacieron"),
  (r"mUChO\[3", "muchos"),
  (r"encontrárons3", "encontráronse"),
  (r"qusdó", "quedó"),
  (r"bebar", "beber"),
  (r"pu3\s*s", "pues"),
  (r"puas\b", "pues"),
  (r"pu·sde", "puede"),
  (r"waE\.hwa", "washwa"),
  (r"Daspués", "Después"),
  (r"Dsspués", "Después"),
  (r"Luepo", "Luego"),
  (r"Lusgo", "Luego"),
  (r"\b1bq\b", "Iba"),
  (r"\bvso\b", "veo"),
  (r"IDee", "lame"),
  (r"com3r", "comer"),
  (r"cast311anc", "castellano"),
  (r"aauardis\s*nte", "aguardiente"),
  (r"aprerid[ií]a", "aprendía"),
  (r"S-9", "se"),
]

# Marcadores de oración ilegibles que la secuencia (n-1, n+1) confirma:
# en 7.3 el «(8)» se leyó «(S?».
MARCADOR_MANUAL = [("(S?", "(8)")]

# Límites de unidad restaurados con la sección paralela como evidencia
# (el marcador se perdió en el OCR). (relato, sección, unidad, marca, unidad nueva)
LIMITES_MANUALES = [
  # 1.1: la unidad 11 empieza en «Watchwaqa ish ch'ipkunaushqa…» (la glosa
  # 1.2 (11) dice «Washwa-pues sin pájaros-pues…»; el «ish» intercalado es un
  # fragmento duplicado del OCR, ver extraction-vol1.md).
  (1, 1, 10, "Watchwaqa ish ch'ipkunaushqa", 11),
  # 5.2: el marcador (10) quedó desplazado tras la unidad 11; la unidad 10
  # empieza en «Car-':Un batán…» («Carga un batán…» en 5.3 (10)).
  (5, 2, 9, "Car- ':Un", 10),
]

# Unidades cuyo reparto es dudoso porque el OCR desplazó líneas de lugar
# (el texto está completo pero la frontera entre unidades puede estar corrida);
# se marcan doubtful-ocr y quedan para revisión humana.
DUDOSOS_MANUALES = [(1, 1, 17), (1, 1, 18), (1, 1, 19)]  # marcador (18) desplazado, p. 78

# ---------------------------------------------------------------- extracción

def lineas_pagina(rm, interp, dev, pagina):
  """Devuelve (x0, y0, texto) de cada línea de texto de la página."""
  interp.process_page(pagina)
  out = []
  for el in dev.get_result():
    if isinstance(el, LTTextContainer):
      for sub in el:
        if isinstance(sub, LTTextLine):
          t = sub.get_text().rstrip("\n")
          if t.strip():
            out.append((sub.x0, sub.y0, t))
  return out

def punto_corte(visuales):
  """Columnas: los dos grupos (runs) más poblados de x0 mínimos son los bordes
  izquierdos de las columnas. Devuelve (punto de corte, x0 donde empieza la
  columna derecha) o None si la página se trata como una sola columna.
  Ignora valores aislados (números de página, fragmentos sueltos)."""
  xs = sorted(v[0] for v in visuales)
  runs, ini, fin, n = [], xs[0], xs[0], 1
  for v in xs[1:]:
    if v - fin < 15:
      fin, n = v, n + 1
    else:
      runs.append((ini, fin, n))
      ini, fin, n = v, v, 1
  runs.append((ini, fin, n))
  runs.sort(key=lambda r: -r[2])
  if len(runs) < 2 or runs[1][2] < 5:
    return None
  a, b = sorted(runs[:2], key=lambda r: r[0])
  if b[0] - a[1] < 40:  # canal demasiado estrecho: se trata como una columna
    return None
  return (a[1] + b[0]) / 2, b[0]

def extraer_columnas(lineas):
  """Reordena la página a lectura correcta. Línea visual = fragmentos con el
  mismo y0 exacto (los de una misma línea impresa comparten línea base). La
  columna se decide por el x0 del fragmento más a la izquierda; si una línea
  visual mezcla ambas columnas (colisión de y0), los fragmentos que empiezan en
  el borde izquierdo real de la columna derecha se separan como línea propia."""
  por_y = {}
  for x, y, t in lineas:
    por_y.setdefault(round(y, 2), []).append((x, t))
  visuales = []
  for y, frags in por_y.items():
    frags.sort()
    visuales.append((frags[0][0], y, frags))
  corte = punto_corte(visuales)
  if corte is None:
    visuales.sort(key=lambda v: -v[1])
    return "\n".join(" ".join(t for _, t in v[2]) for v in visuales)
  corte, inicio_der = corte
  izq, der = [], []
  for x0, y, frags in visuales:
    if x0 >= corte:
      der.append((y, " ".join(t for _, t in frags)))
    else:
      propio = " ".join(t for x, t in frags if x < inicio_der)
      ajeno = [t for x, t in frags if x >= inicio_der]
      if propio:
        izq.append((y, propio))
      if ajeno:
        der.append((y, " ".join(ajeno)))
  izq.sort(key=lambda p: -p[0])
  der.sort(key=lambda p: -p[0])
  return "\n".join(t for _, t in izq + der)

def extraer_paginas():
  """Extrae las 15 páginas: plana, salvo las de PAGINAS_COLUMNAS (layout-aware)."""
  rm = PDFResourceManager()
  dev = PDFPageAggregator(rm, laparams=LAParams())
  interp = PDFPageInterpreter(rm, dev)
  paginas = []
  with open(PDF, "rb") as f:
    for i, p in enumerate(PDFPage.get_pages(f)):
      if i in PAGINAS_COLUMNAS:
        paginas.append(extraer_columnas(lineas_pagina(rm, interp, dev, p)))
      else:
        paginas.append(extract_text(str(PDF), page_numbers=[i]).replace("\x0c", ""))
  return paginas

# ------------------------------------------------------------------ limpieza

def es_numero_pagina(s):
  m = re.match(r"^[\s'.&]*(\d{1,2})[\s.,]*$", s)
  if not m:
    return False
  return int(m.group(1)) in range(77, 92) or "&" in s  # «' &2» = pág. 82

def limpiar_pagina(texto, estadisticas):
  """Elimina cabeceras de revista, números de página y notas al pie."""
  lineas = texto.splitlines()
  out = []
  i = 0
  while i < len(lineas):
    s = lineas[i].strip()
    if (re.match(r"REVISTA\s+DEL\s+MUSEO", s) or re.match(r"TEXTOS\s+DEL\s+HAQE", s)
        or re.match(r"^\(Continuará\)", s)
        or re.match(r"^[\s\\\"'.,;:·_\-]+$", s)
        or re.match(r"^\(?\s*[CI]?[Ii]nfor\w*[-:]?\s*$", s)  # fragmento de informante roto
        or es_numero_pagina(s)):
      i += 1
      continue
    recorte = None
    for ini_pat, fin_pat in NOTAS_PIE:
      if re.match(ini_pat, s):
        recorte = (ini_pat, fin_pat)
        break
    if recorte:
      nota = [s]
      i += 1
      if recorte[1]:
        while i < len(lineas) and not re.match(recorte[1], lineas[i].strip()):
          nota.append(lineas[i].strip())
          i += 1
        nota.append(lineas[i].strip() if i < len(lineas) else "")
        i += 1  # consume también la línea final de la nota
      estadisticas["notas_pie"].append(" / ".join(x for x in nota if x))
      continue
    out.append(s)
    i += 1
  return "\n".join(out)

def limpiar_jqr(t, estadisticas):
  """Limpieza conservadora del texto jaqaru (sección X.1)."""
  # apóstrofo huérfano tras guion de partición: «ch'ip- '» -> «ch'ip-»
  t, n = re.subn(r"-\s*'", "-", t)
  estadisticas["apostrofos"] += n
  # guiones de partición de línea: «pampa-\nru» -> «pamparu»
  total = 0
  while True:
    t, n = re.subn(r"(\w)-\s*\n\s*(\w)", r"\1\2", t)
    total += n
    if n == 0 or total > 200:
      break
  estadisticas["guiones"] += total
  # ñ leída como «n.» o «n.n»: «uk.n.» -> «ukña», «yan.n.a» -> «yaña»
  t, n1 = re.subn(r"n\.n\.", "ñ", t)
  t, n2 = re.subn(r"\.n\.", "ñ", t)
  t, n3 = re.subn(r"n\.(?=[a-z])", "ñ", t)
  if n1 + n2 + n3:
    estadisticas["enies"] += n1 + n2 + n3
    estadisticas["palabras_enie"].extend(
      re.findall(r"\S*ñ\S*", t)[:0] or [])  # (se listan aparte, ver main)
  # punto intrapalabra por el OCR: «Exa. min» -> «Examin» (Examen)
  t, n = re.subn(r"Exa\.\s*min\b", "Examin", t)
  estadisticas["puntos"] += n
  return t

def corregir_espanol(t, estadisticas):
  """Misreads del español documentados (secciones X.2 y X.3)."""
  for pat, cor in MISREADS:
    t, n = re.subn(pat, cor, t)
    if n:
      estadisticas["misreads"][pat] = estadisticas["misreads"].get(pat, 0) + n
  return t

# ------------------------------------------------------- marcadores (N)

MARCADOR = re.compile(
  r"\(([\dOolISW\-\.]{1,5})\)"          # «(N)» completo, con ruido: «(W)», «(-l6)»
  r"|\(([\dOolISW\-\.]{2,5})(?=\s)"     # sin paréntesis de cierre: «(8l», «(12»
  r"|(?<=[\s\.])([0-9OolISW]{1,3})\)"   # solo cierre: «OS)» = (15)
  r"|(?<=[\s\.])(\d{1,2})\.(?=\s|$)"    # sin paréntesis: «12.»
)

def interpretar(cad, previo):
  """Adivina el número de unidad que leyó el OCR. Solo acepta valores que
  encajan en la secuencia creciente; si no encaja, no es un marcador."""
  s = re.sub(r"[-\.\s]", "", cad)
  if not s or len(s) > 3:
    return None
  alternativas = {"O": "01", "o": "01", "l": "1", "I": "1", "i": "1",
                  "S": "5", "s": "5", "W": "9", "w": "9"}
  valores = set()
  def expandir(prefijo, resto):
    if not resto:
      if prefijo:
        v = int(prefijo)
        if 0 <= v <= 30:  # el 0 permite leer «(0)» como 10 vía la regla +10
          valores.add(v)
      return
    ch = resto[0]
    if ch.isdigit():
      expandir(prefijo + ch, resto[1:])
    elif ch in alternativas:
      for a in alternativas[ch]:
        expandir(prefijo + a, resto[1:])
  expandir("", s)
  if len(s) > 1 and s[-1] in "lIi":
    expandir("", s[:-1])  # «l/I» final pegada es ruido: «(8l» = 8
  if previo + 1 in valores:
    return previo + 1
  mayores = sorted(v for v in valores if v > previo)
  if mayores:
    return mayores[0]  # hueco: falta el marcador de previo+1
  # un solo dígito: el OCR perdió el «1» de las decenas (11->1, 15->5, 10->0)
  if len(s) == 1:
    for v in valores:
      if v + 10 == previo + 1:
        return v + 10
  return None

def parsear_unidades(contenido, tipo, estadisticas):
  """Divide una sección en unidades numeradas. Devuelve {n: {"texto", "notas"}}."""
  if tipo == 1:
    contenido = limpiar_jqr(contenido, estadisticas)
  else:
    contenido = corregir_espanol(contenido, estadisticas)
  unidades = {}
  inicial = []      # texto antes del primer marcador
  n_actual = None
  pos = 0
  previo = 0
  for m in MARCADOR.finditer(contenido):
    cad = next(g for g in m.groups() if g is not None)
    destino = unidades[n_actual]["trozos"] if n_actual is not None else inicial
    destino.append(contenido[pos:m.start()])
    pos = m.end()
    n = interpretar(cad, previo)
    if n is not None and n > previo:
      if n_actual is None and n > 2:
        # texto inicial anómalo: se adjunta a la primera unidad (conservador)
        pass
      notas = set()
      if m.group(0) != f"({n})":
        notas.add("marcador-reparado")
        estadisticas["reparados"].append(f"{m.group(0)}->{n}")
      if n_actual is not None and n > previo + 1:
        notas.add("hueco")
      unidades[n] = {"trozos": [], "notas": notas}
      n_actual = n
      previo = n
    else:
      # marcador ilegible o fuera de secuencia: se descarta su literal
      # (documentado) y el texto sigue en la unidad en curso
      estadisticas["rechazados"].append(m.group(0))
      if n_actual is not None:
        unidades[n_actual]["notas"].add("marcador-rechazado")
  if n_actual is not None:
    unidades[n_actual]["trozos"].append(contenido[pos:])
  else:
    inicial.append(contenido[pos:])
  # texto inicial: unidad 1 sin marcador o marcador (1) desplazado
  texto_inicial = " ".join(" ".join(inicial).split())
  if texto_inicial and unidades:
    primero = min(unidades)
    if primero == 2:
      unidades[1] = {"trozos": [texto_inicial], "notas": {"numero-inferido"}}
      estadisticas["inferidos"].append(1)
    else:
      unidades[primero]["trozos"].insert(0, texto_inicial + " ")
      unidades[primero]["notas"].add("marcador-desplazado")
  for u in unidades.values():
    u["texto"] = re.sub(r"^[\s.,;:·_\-]+", "", " ".join(" ".join(u["trozos"]).split()))
    u.pop("trozos", None)
  return unidades

# ------------------------------------------------------------- segmentación

# tolera basura del OCR antes del número (la línea de 3.3 empieza con comilla)
ENCABEZADO_RE = re.compile(r"(?m)^[\s\"'´`\.]*([1-7])\.([123])\.-")
SUBSECCION_RE = re.compile(r"(?m)^[^A-Za-z0-9]{0,3}([123])\s*\.\s*-")
ESPERADOS = [(r, s) for r in range(1, 8) for s in (1, 2, 3)]

def segmentar(texto, estadisticas):
  """Corta el texto en secciones (relato, sección) y, en el relato 7, en
  subsecciones. Devuelve {(relato, sec): {sub: unidades}}."""
  for viejo, nuevo in MARCADOR_MANUAL:
    assert texto.count(viejo) == 1, f"marca manual «{viejo}» no encontrada o repetida"
    texto = texto.replace(viejo, nuevo)
  for pat, cor in ENCABEZADOS:
    texto, n = re.subn(pat, cor, texto)
    assert n == 1, f"encabezado no normalizado (n={n}): {pat}"
  marcas = list(ENCABEZADO_RE.finditer(texto))
  hallados = [(int(m.group(1)), int(m.group(2))) for m in marcas]
  assert hallados == ESPERADOS, f"encabezados: {hallados}"
  secciones = {}
  for k, m in enumerate(marcas):
    relato, sec = hallados[k]
    fin = marcas[k + 1].start() if k + 1 < len(marcas) else len(texto)
    contenido = texto[m.end():fin]
    if sec == 1:
      # elimina el bloque de informante donde sea que el OCR lo dejó
      contenido = re.sub(INFORMANTE_GLOBAL, " ", contenido)
      contenido = re.sub(TITULOS_X1[relato], "", contenido)
      contenido = re.sub(RESTO_INFORMANTE, "", contenido)
    else:
      # resto del propio encabezado («Traducción literal.»)
      contenido = re.sub(r"^\s*Traducci[oó]n\s+(?:literal|[Ll]ibre)\s*[-\s.]*", "", contenido)
    if relato == 7:
      subs = list(SUBSECCION_RE.finditer(contenido))
      assert len(subs) == 2, f"subsecciones de 7.{sec}: {len(subs)}"
      cortes = [(None, contenido[:subs[0].start()])]
      cortes.append((1, contenido[subs[0].end():subs[1].start()]))
      cortes.append((2, contenido[subs[1].end():]))
      pares = [(sub + 1 if sub is not None else None, txt) for sub, txt in cortes]
      secciones[(7, sec)] = {sub: parsear_unidades(txt, sec, estadisticas)
                             for sub, txt in pares}
    else:
      secciones[(relato, sec)] = {None: parsear_unidades(contenido, sec, estadisticas)}
  return secciones

def aplicar_limites_manuales(secciones, estadisticas):
  """Restaura unidades cuyo marcador se perdió, con la sección paralela como
  evidencia (ver LIMITES_MANUALES)."""
  for relato, sec, unidad, marca, nueva in LIMITES_MANUALES:
    unidades = secciones[(relato, sec)][None]
    if nueva in unidades or unidad not in unidades:
      continue
    texto = unidades[unidad]["texto"]
    idx = texto.find(marca)
    if idx < 0:
      raise SystemExit(f"límite manual no encontrado: t{relato}.{sec} u{unidad} «{marca}»")
    unidades[unidad]["texto"] = re.sub(r"[\s.,;:·_\-]+$", "", texto[:idx])
    unidades[unidad]["notas"].add("limite-manual")
    unidades[nueva] = {"texto": re.sub(r"^[\s.,;:·_\-]+", "", texto[idx:]),
                       "notas": {"limite-manual"}}
    estadisticas["limites"].append(f"t{relato}.{sec}: u{unidad} -> u{nueva}")

# ------------------------------------------------------------------ salida

def escribir_csv(ruta, cabecera, filas):
  with open(ruta, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(cabecera)
    w.writerows(filas)

def main():
  estadisticas = {"guiones": 0, "apostrofos": 0, "enies": 0, "puntos": 0,
                  "palabras_enie": [], "misreads": {}, "notas_pie": [],
                  "reparados": [], "rechazados": [], "inferidos": [], "limites": []}
  paginas = extraer_paginas()
  texto = "\n".join(limpiar_pagina(p, estadisticas) for p in paginas)
  secciones = segmentar(texto, estadisticas)
  aplicar_limites_manuales(secciones, estadisticas)
  for relato, sec, n in DUDOSOS_MANUALES:
    secciones[(relato, sec)][None][n]["notas"].add("limite-desplazado")

  alineadas, glosas, monos = [], [], []
  sin_par = []
  for relato in range(1, 8):
    s1 = secciones[(relato, 1)]
    s2 = secciones[(relato, 2)]
    s3 = secciones[(relato, 3)]
    subs = sorted(s1, key=lambda s: (s is not None, s))
    # numeración global de las subsecciones del relato 7 según la sección X.1
    desplaz, acum = {}, 0
    for sub in subs:
      desplaz[sub] = acum
      acum += max(s1[sub])
    for sub in subs:
      for n in sorted(s1[sub]):
        jqr = s1[sub][n]
        glosa = s2.get(sub, {}).get(n)
        libre = s3.get(sub, {}).get(n)
        uid = f"v1-t{relato:02d}-u{desplaz[sub] + n:03d}"
        notas = set(jqr["notas"])
        for otro in (glosa, libre):
          if otro:
            notas |= set(otro["notas"])
        nota = "doubtful-ocr" if notas else ""
        if libre:
          alineadas.append([uid, str(relato), LENGUA[relato], "sentence",
                            jqr["texto"], libre["texto"], nota])
        if glosa:
          glosas.append([uid, jqr["texto"], glosa["texto"], nota])
        if not libre and not glosa:
          monos.append([uid, str(relato), LENGUA[relato], jqr["texto"], nota])
    # unidades de X.2/X.3 sin correspondiente jaqaru (no entran en ningún CSV)
    for sub in subs:
      for n in sorted(set(s2.get(sub, {})) - set(s1[sub])):
        sin_par.append(f"t{relato} X.2 u{n}")
      for n in sorted(set(s3.get(sub, {})) - set(s1[sub])):
        sin_par.append(f"t{relato} X.3 u{n}")

  # comprobaciones
  assert alineadas and glosas, "no se obtuvo ningún par"
  assert all(len(f) == 7 for f in alineadas) and all(len(f) == 4 for f in glosas)
  assert all(len(f) == 5 for f in monos)
  SALIDA.mkdir(parents=True, exist_ok=True)
  escribir_csv(SALIDA / "vol1.aligned.csv",
               ["unit_id", "relato", "lang", "type", "jqr_raw", "esp_raw", "notes"], alineadas)
  escribir_csv(SALIDA / "vol1.gloss.csv",
               ["unit_id", "jqr_raw", "gloss_raw", "notes"], glosas)
  escribir_csv(SALIDA / "vol1.monolingual.csv",
               ["unit_id", "relato", "lang", "jqr_raw", "notes"], monos)
  # notas al pie separadas del cuerpo (metadatos del editor, no texto del relato)
  with open(SALIDA / "vol1.footnotes.txt", "w", encoding="utf-8", newline="") as f:
    for n, nota in enumerate(estadisticas["notas_pie"], 1):
      f.write(f"[{n}] {nota}\n")

  # informe de la ejecución
  print("== unidades por sección ==")
  for (relato, sec) in sorted(secciones):
    for sub, unidades in sorted(secciones[(relato, sec)].items(),
                                key=lambda kv: (kv[0] is not None, kv[0])):
      nums = sorted(unidades)
      roto = [f"{a}-{b}" for a, b in zip(nums, nums[1:]) if b != a + 1]
      etiqueta = f"t{relato}.{sec}" + (f" sub{sub}" if sub else "")
      print(f"  {etiqueta:12s} {len(nums):2d} unidades  {nums[0]}-{nums[-1]}"
            + (f"  HUECOS: {roto}" if roto else ""))
  print(f"\nalineadas (X.1<->X.3): {len(alineadas)}")
  print(f"glosas     (X.1<->X.2): {len(glosas)}")
  print(f"monolingües (sin par):  {len(monos)}")
  dudosas = sum(1 for f in alineadas + glosas if f[-1] == "doubtful-ocr")
  print(f"filas con doubtful-ocr: {dudosas}")
  if sin_par:
    print("unidades X.2/X.3 sin par jaqaru (descartadas):", ", ".join(sin_par))
  print(f"\nguiones unidos: {estadisticas['guiones']}, apóstrofos huérfanos: {estadisticas['apostrofos']}, "
        f"ñ corregidas: {estadisticas['enies']}, puntos intrapalabra: {estadisticas['puntos']}")
  print("misreads:", estadisticas["misreads"])
  print("notas al pie eliminadas:", len(estadisticas["notas_pie"]))
  print("marcadores reparados:", estadisticas["reparados"])
  print("marcadores rechazados:", estadisticas["rechazados"])
  print("unidades con número inferido:", estadisticas["inferidos"])
  print("límites manuales:", estadisticas["limites"])
  print(f"\nOK -> {SALIDA}/vol1.aligned.csv, vol1.gloss.csv, vol1.monolingual.csv")

if __name__ == "__main__":
  main()
