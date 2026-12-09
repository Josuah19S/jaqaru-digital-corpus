"""Extrae el glosario castellano-jaqaru del "Tesoro de nombres jaqaru" (Payano) a CSV.

  python -I scripts/payano_tesoro_glosario.py

Reprocesa el PDF original data/raw/payano-tesoro-nombres-jaqaru/glosario.pdf y
genera data/processed/payano-tesoro/glosario.csv con columnas
id,source,jqr_raw,jqr,esp,pos.

Maquetacion del PDF (tabla sin bordes ni separadores, 8 paginas):
  x < 75 pt     ordinal + castellano (una entrada nueva abre con "N  texto")
  75-205 pt     continuacion del castellano
  x >= 205 pt   jaqaru
Algunos renglones funden castellano y jaqaru en un solo objeto de pdfminer,
por eso el reparto en columnas se hace caracter a caracter segun su x0.

Ortografia: la fuente ya usa el alfabeto oficial (tx, cx, tz, nh, sh, ch, ll,
k', p', q', t'...), asi que NO se aplican las equivalencias pre-oficiales de
scripts/normalize_vocab_csv.py (ty->tx, tr->cx, kh->k''...). Su unica
convencion no oficial es la comilla doble " como abreviatura tipografica de la
aspirada '' (evidencia: apsap" = apsap''a, kikip" = kikip''wa, ukp" = ukp''...
en el Vocabulario de Belleza); la glotalizada ' ya es oficial y se conserva.

Dependencia: pdfminer.six (ya presente en el entorno; el script viejo usaba
pdfplumber, que no esta instalado).
"""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

try:
  from pdfminer.high_level import extract_pages
  from pdfminer.layout import LAParams, LTChar, LTTextLineHorizontal
except ImportError:
  sys.exit("Falta 'pdfminer.six'. Instalala con: pip install pdfminer.six")

ENTRADA = Path("data/raw/payano-tesoro-nombres-jaqaru/glosario.pdf")
SALIDA = Path("data/processed/payano-tesoro/glosario.csv")

FUENTE = "payano-tesoro"

# Fronteras horizontales de las columnas, en puntos PDF (medidas sobre el PDF:
# los ordinales arrancan en x=61, el castellano en x~76 y el jaqaru en x~212).
ORD_X = 75.0
JQR_X = 205.0

# Ordinal de entrada nueva: "12", "12." o "12)" seguido del castellano.
ORD_RE = re.compile(r"^(\d{1,4})[.)]?\s+(.*)$")

# Pie de pagina: renglon con solo cifras (foliacion del folleto original).
SOLO_DIGITOS = re.compile(r"^[\d\s]+$")


def limpiar(texto: str) -> str:
  """Colapsa espacios (incluidos los no separables del PDF) y recorta bordes."""
  return re.sub(r"\s+", " ", texto.replace("\xa0", " ")).strip()


def renglones(pagina) -> list[LTTextLineHorizontal]:
  """Aplana la jerarquia de objetos de pdfminer y ordena de arriba a abajo."""
  def aplanar(objetos):
    for el in objetos:
      if isinstance(el, LTTextLineHorizontal):
        yield el
      else:
        try:
          yield from aplanar(el)
        except TypeError:
          pass  # hoja que no contiene renglones (imagen, rectangulo...)
  return sorted(aplanar(pagina), key=lambda l: -l.y0)


def partir_linea(linea: LTTextLineHorizontal) -> tuple[str, str]:
  """Reparte los caracteres de un renglon en (castellano, jaqaru) segun su x0.

  Los LTAnno (espacios/saltos que pdfminer inserta al cambiar de columna) no
  tienen coordenada: se asignan a la columna del caracter anterior para no
  perder separadores.
  """
  esp: list[str] = []
  jqr: list[str] = []
  col = esp  # columna del ultimo caracter visto
  for el in linea:
    if isinstance(el, LTChar):
      col = esp if el.x0 < JQR_X else jqr
      col.append(el.get_text())
    else:
      col.append(el.get_text())
  return limpiar("".join(esp)), limpiar("".join(jqr))


def extraer(ruta: Path) -> list[tuple[str, str]]:
  """Recorre el PDF y devuelve las entradas como (jqr_raw, esp) en orden.

  Un renglon de la columna izquierda que abre con un ordinal inicia una entrada;
  los demas renglones prolongan la entrada abierta (tambien entre paginas).
  Titulos y cabeceras caen antes de la primera entrada y se descartan solos.
  """
  if not ruta.is_file():
    raise FileNotFoundError(f"No se encontro el PDF de entrada: {ruta}")

  entradas: list[tuple[str, str]] = []
  esp_actual: list[str] | None = None
  jqr_actual: list[str] | None = None

  try:
    for pagina in extract_pages(ruta, laparams=LAParams()):
      for linea in renglones(pagina):
        texto = linea.get_text().strip()
        if not texto or SOLO_DIGITOS.match(texto):
          continue  # renglon vacio o pie de pagina numerico
        esp, jqr = partir_linea(linea)

        if linea.x0 < ORD_X:
          m = ORD_RE.match(esp)
          if not m:
            continue  # titulo o cabecera fuera de la tabla
          esp_actual = [m.group(2)]
          # El propio renglon puede traer el jaqaru fundido en la misma linea.
          jqr_actual = [jqr] if jqr else []
          entradas.append(("", ""))  # se rellena al cerrar la entrada
        elif esp_actual is None:
          continue  # ruido antes de la primera entrada
        else:
          if esp:
            esp_actual.append(esp)
          if jqr:
            jqr_actual.append(jqr)

        entradas[-1] = (limpiar(" ".join(jqr_actual)), limpiar(" ".join(esp_actual)))
  except Exception as exc:  # PDF corrupto, cifrado o ilegible
    raise RuntimeError(f"No se pudo procesar el PDF '{ruta}': {exc}") from exc

  return entradas


def normalizar(jqr_raw: str) -> str:
  """Lleva jqr_raw al alfabeto oficial.

  La fuente ya es oficial salvo la comilla doble ", abreviatura tipografica
  de la aspirada '' (ver cabecera del modulo); la glotalizada ' se conserva.
  """
  return jqr_raw.replace('"', "''")


def main() -> int:
  sys.stdout.reconfigure(encoding="utf-8", errors="replace")

  try:
    entradas = extraer(ENTRADA)
  except (FileNotFoundError, RuntimeError) as exc:
    print(f"Error: {exc}", file=sys.stderr)
    return 1

  # Una entrada sin glosa castellana o sin texto jaqaru no aporta lemas.
  validas = [(jqr, esp) for jqr, esp in entradas if jqr and esp]
  if not validas:
    print(f"Error: no se extrajo ninguna entrada de '{ENTRADA}'.", file=sys.stderr)
    return 1

  filas = []
  for jqr_raw, esp in validas:
    pid = f"pt-{len(filas) + 1:03d}"
    filas.append([pid, FUENTE, jqr_raw, normalizar(jqr_raw), esp, ""])

  # Autocomprobacion del esquema antes de escribir.
  assert len({f[0] for f in filas}) == len(filas), "ids duplicados"
  assert all(len(f) == 6 for f in filas), "filas sin las 6 columnas"

  SALIDA.parent.mkdir(parents=True, exist_ok=True)
  # newline="" es obligatorio: deja que el modulo csv controle el fin de linea.
  with SALIDA.open("w", encoding="utf-8", newline="") as fh:
    escritor = csv.writer(fh)
    escritor.writerow(["id", "source", "jqr_raw", "jqr", "esp", "pos"])
    escritor.writerows(filas)

  cambiadas = sum(1 for f in filas if f[2] != f[3])
  print(f"Entradas extraidas: {len(filas)} (descartadas por celdas vacias: {len(entradas) - len(validas)})")
  print(f"jqr normalizadas (\" -> ''): {cambiadas}")
  print(f"CSV -> {SALIDA}")
  return 0


if __name__ == "__main__":
  raise SystemExit(main())
