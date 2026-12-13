# -*- coding: utf-8 -*-
"""Normaliza la ortografia de Farfan (1945-1948) al alfabeto oficial
(RD 0628-2010-ED). Tabla derivada por evidencia: prompts/normalization-farfan.md.

Solo para texto JAQARU (las columnas kawki y espanol quedan raw).
Orden: digrafos -> h suelta -> vocales. La h de ch/sh/nh NO se toca.
"""
import re

# (Santiago Chau 13/12/2026: tkye->txi, tr->cx, ts->tz, th=t''; prestamos conservan tr)
# Orden: tkye -> prestamos tr protegidos -> tr -> digrafos -> h suelta -> vocales.
_PRESTAMOS_TR = ["trabai", "silvistri"]  # como rijistral/tistritu en el vocabulario oficial

_REGLAS = [
  ("tkye", "txi"),  # antes que e->i, que si no tapa la secuencia
  ("tr", "cx"),     # el alfabeto oficial no tiene tr (Santiago Chau 13/12)
  ("ts", "tz"),     # el oficial no tiene ts; con lookahead (ts)!h para no tocar t+sh
  ("chh", "ch''"),
  ("ph", "p''"),
  ("kh", "k''"),
  ("qh", "q''"),
  ("th", "t''"),  # Santiago Chau 13/12: th = t'' (aspirada)
  ("h", "j"),     # aplicada con lookbehind (?<![csn]) para no tocar ch/sh/nh
  ("e", "i"),
  ("o", "u"),
  # tildes sobrevivientes del OCR de Farfán (la RD 0628-2010-ED no tiene é/ó)
  ("é", "í"),
  ("ó", "ú"),
]

_H_SUELTA = re.compile(r"(?<![csnCSN])h")
_H_SUELTA_CAP = re.compile(r"(?<![CSNcsn])H")
# ts -> tz salvo t+sh (sh es digrafo: wantshinna NO es wan-ts-hinna)
_TS = re.compile(r"ts(?!h)")
_TS_CAP = re.compile(r"Ts(?!h)")

def normalize_farfan(texto):
  """Devuelve el texto jaqaru de Farfan normalizado al alfabeto oficial."""
  if not texto:
    return texto
  t = texto
  # proteger prestamos espanoles con tr (conservan tr, como rijistral oficial)
  for i, p in enumerate(_PRESTAMOS_TR):
    t = t.replace(p, f"\x00{i}\x00")
  for a, b in _REGLAS:
    if a == "h":
      # h suelta: no tocar ch/sh/nh (ni CH/SH/NH)
      t = _H_SUELTA.sub("j", t)
      t = _H_SUELTA_CAP.sub("J", t)
    elif a == "ts":
      t = _TS.sub("tz", t)
      t = _TS_CAP.sub("Tz", t)
    else:
      t = t.replace(a, b)
      t = t.replace(a.capitalize(), b.capitalize())
  for i, p in enumerate(_PRESTAMOS_TR):
    t = t.replace(f"\x00{i}\x00", p)
  return t

if __name__ == "__main__":
  import sys
  sys.stdout.reconfigure(encoding="utf-8", errors="replace")
  pruebas = [
    ("haqe", "jaqi"),
    ("Urqo", "Urqu"),          # la mayuscula se conserva
    ("atuqo", "atuqu"),
    ("chuhchu", "chujchu"),
    ("hayllatha", "jayllat''a"),
    ("washwa", "washwa"),      # sh NO se toca; tch = tch (Santiago Chau)
    ("watchwa", "watchwa"),    # tch se conserva
    ("ch'ip", "ch'ip"),        # glotalizada igual
    ("ñamp'an", "ñamp'an"),
    ("Shukipha", "Shukip''a"),
    ("señalayt'inna", "siñalayt'inna"),  # prestamo adaptado a 3 vocales
    ("alóskámyawa", "alúskámyawa"),       # tilde OCR sobre o; el á se conserva
    ("Ókashu", "Úkashu"),                # mayuscula se conserva
    ("trunka", "cxunka"),      # tr -> cx (Santiago Chau; cxunka 'diez' en Belleza)
    ("qantris", "qancxis"),    # qancxis 'siete' en Belleza
    ("utkye", "utxi"),         # tkye -> txi (Santiago Chau)
    ("mayatskha", "mayatzk''a"),  # ts -> tz (Santiago Chau)
    ("qontsina", "quntzina"),     # ts -> tz + o -> u
    ("wantshinna", "wantshinna"),  # t+sh: la regla ts NO toca (sh es digrafo)
    ("uktshuqa", "uktshuqa"),      # idem
    ("trabai", "trabai"),      # prestamo: conserva tr
    ("silvistri", "silvistri"),  # prestamo: conserva tr
  ]
  fallos = 0
  for entrada, esperado in pruebas:
    salida = normalize_farfan(entrada)
    ok = salida == esperado
    fallos += not ok
    print(("PASS" if ok else "FAIL"), entrada, "->", salida, ("(esperado " + esperado + ")" if not ok else ""))
  sys.exit(1 if fallos else 0)
