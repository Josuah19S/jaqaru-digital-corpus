# Jaqaru Digital Corpus

A repository dedicated to compiling Jaqaru texts and building a Spanish–Jaqaru parallel corpus.

Jaqaru [txák-ar-u] is a language of the Aru family spoken in Tupe, Yauyos (Peru). This
project digitizes lexical and textual sources into structured, machine-readable datasets.

## Acknowledgments

Special thanks to linguist **Neli Belleza Castro** for her valuable contributions to this
project, sharing her knowledge, guidance and the Jaqaru vocabulary.

## Repository structure

```
data/raw/      Source PDFs and video captures (do not edit)
data/processed/  Intermediate outputs (regenerable via scripts)
data/final/      Final datasets:
                 jaqaru-ortography.csv   official alphabet, 39 phonemes (RD 0628-2010-ED)
                 jaqaru-vocabulary.csv    6,892 lemmas (id,jqr,esp,pos)
                 jaqaru-digital-corpus.csv  parallel corpus, 2,215 pairs (jqr,esp)
scripts/        Python utilities (extraction, cleaning, normalization, merge)
prompts/        Extraction and normalization specifications
```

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
- pypdf (PDF text extraction; alternatives: pdfminer.six, PyMuPDF)
- yt-dlp
- easyocr
- pillow
- opencv-python-headless