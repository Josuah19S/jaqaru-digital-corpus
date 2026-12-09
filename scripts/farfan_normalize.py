# -*- coding: utf-8 -*-
"""Normaliza la ortografia de Farfan (1945-1948) al alfabeto oficial
(RD 0628-2010-ED). Tabla derivada por evidencia: prompts/normalization-farfan.md.

Solo para texto JAQARU (las columnas kawki y espanol quedan raw).
Orden: digrafos -> h suelta -> vocales. La h de ch/sh/nh NO se toca.
"""
import re

# (digrafos mas largos primero; luego h suelta; luego vocales del sistema de 5 al de 3)
_REGLAS = [
  ("chh", "ch''"),
  ("ph", "p''"),
  ("kh", "k''"),
  ("qh", "q''"),
  ("th", "t''"),  # decision del autor (regla Belleza); la evidencia directa apunta a t
  ("h", "j"),     # aplicada con lookbehind (?<![csn]) para no tocar ch/sh/nh
  ("e", "i"),
  ("o", "u"),
  # tildes sobrevivientes del OCR de Farfán (la RD 0628-2010-ED no tiene é/ó)
  ("é", "í"),
  ("ó", "ú"),
]

_H_SUELTA = re.compile(r"(?<![csnCSN])h")
_H_SUELTA_CAP = re.compile(r"(?<![CSNcsn])H")

def normalize_farfan(texto):
  """Devuelve el texto jaqaru de Farfan normalizado al alfabeto oficial."""
  if not texto:
    return texto
  t = texto
  for a, b in _REGLAS:
    if a == "h":
      # h suelta: no tocar ch/sh/nh (ni CH/SH/NH)
      t = _H_SUELTA.sub("j", t)
      t = _H_SUELTA_CAP.sub("J", t)
    else:
      t = t.replace(a, b)
      t = t.replace(a.capitalize(), b.capitalize())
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
    ("washwa", "washwa"),      # sh NO se toca
    ("ch'ip", "ch'ip"),        # glotalizada igual
    ("ñamp'an", "ñamp'an"),
    ("Shukipha", "Shukip''a"),
    ("señalayt'inna", "siñalayt'inna"),  # prestamo adaptado a 3 vocales
    ("alóskámyawa", "alúskámyawa"),       # tilde OCR sobre o; el á se conserva
    ("Ókashu", "Úkashu"),                # mayuscula se conserva
  ]
  fallos = 0
  for entrada, esperado in pruebas:
    salida = normalize_farfan(entrada)
    ok = salida == esperado
    fallos += not ok
    print(("PASS" if ok else "FAIL"), entrada, "->", salida, ("(esperado " + esperado + ")" if not ok else ""))
  sys.exit(1 if fallos else 0)
