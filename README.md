# Jaqaru Digital Corpus

A repository dedicated to compiling Jaqaru texts and building a Spanish–Jaqaru parallel corpus.

Jaqaru [txák-ar-u] is a language of the Aru family spoken in Tupe, Yauyos (Peru). This
project digitizes lexical and textual sources into structured, machine-readable datasets.

## Acknowledgments

Special thanks to linguist **Neli Belleza Castro** for her valuable contributions to this
project, sharing her knowledge, guidance and the Jaqaru vocabulary.

## Repository structure

```
data/raw/        Source PDFs and video captures (do not edit)
data/processed/  Intermediate outputs (regenerable via scripts)
data/final/      Final datasets (see data/final/README.md):
                 jaqaru-ortography.csv      official alphabet, 39 phonemes (RD 0628-2010-ED)
                 jaqaru-vocabulary.csv      lemmas only (id,source,jqr,esp,pos) — 7,482
                 jaqaru-digital-corpus.csv  parallel pairs only (id,source,jqr,esp,type,reviewed) — 2,133
                 jaqaru-gloss.csv           morphological glosses (Farfán X.1↔X.2)
                 jaqaru-monolingual.csv     jaqaru text without translation
                 kawki-digital-corpus.csv   kawki pairs, RAW orthography
                 kawki-vocabulary.csv       kawki comparative glossary, RAW
notebooks/       assembler notebook (build_final.ipynb)
scripts/         Python utilities (extraction, cleaning, normalization, merge)
prompts/         Extraction and normalization specifications
docs/            Reports by author (belleza/, farfan/, hardman/, payano/)
```

Sources: the *Vocabulario Jaqaru-Español* (Neli Belleza Castro), TikTok captures from
the same linguist, the *Textos del Haqe-aru o Kawki* by J. M. B. Farfán (1945–1948;
jaqaru from Tupe and kawki from Cachuy, kept separate), and the glossary of the
*Tesoro de nombres jaqaru* (Payano). Hardman's scanned book awaits OCR (phase 2).

Each directory has its own `README.md` with column schemas and dataset details.
The full pipeline (PDF → CSV → cleaned/normalized → final datasets) is documented in
[`AGENTS.md`](AGENTS.md) and [`scripts/README.md`](scripts/README.md).

## Requirements

- Python 3.12+

### Virtual environment

Create a virtual environment and install dependencies.

```
python -m venv <venv_name>
```

Install:
- pdfminer.six (PDF text extraction; used by the current pipeline)
- yt-dlp
- easyocr
- pillow
- opencv-python-headless