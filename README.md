# DEM: Data Engineering & MLOps slides

Lecture slides for the Saxion course Data Engineering & MLOps, written in Markdown and built into HTML
presentations that work offline.

| Week | Topic | Status |
|---|---|---|
| 1 | Introduction & Apache Airflow | [week1/slides.md](week1/slides.md) |
| 2 | Data ingestion with Kafka | [week2/slides.md](week2/slides.md) |
| 3 | RustFS & DVC | PowerPoint only (`DEM-week3-RustFS-DVC.pptx`) |
| 4 | Spark | PowerPoint only (`DEM-week4-Spark.pptx`) |
| 5 | MLflow | PowerPoint only (`DEM-week5-MLFlow.pptx`) |

The `.pptx` files are ignored by git (see `.gitignore`), so they are only on the computer they were made on.

## Quick start

To present, open `week1/index.html` in a browser (Chrome or Edge works best). No server or internet is needed.

To edit, set up once (needs Python 3):

```bash
python3 -m venv deck/.venv && deck/.venv/bin/pip install -r deck/requirements.txt
```

Then edit `week1/slides.md` and rebuild. `--watch` rebuilds on every save; refresh the browser to see it:

```bash
deck/.venv/bin/python deck/build.py week1 --watch
```

Start a new week (creates `week3/` with a starter `slides.md`):

```bash
deck/.venv/bin/python deck/build.py new week3
```

## Two versions from one source

Both versions are built from the same `weekN/slides.md`, so a change only has to be made once.

| Version | Output | Build | Notes |
|---|---|---|---|
| Plain HTML deck | `weekN/index.html` | `deck/build.py` | Presenter window (P), laser pointer (L), overview (O) |
| reveal.js | `reveal/weekN/index.html` | `reveal/build_reveal.py` | Needs `npm install` in `reveal/` once (Node.js). reveal's speaker view (S) and PDF export |

Both outputs are generated: don't edit them by hand.

## Folder layout

```
deck/                 shared by all weeks
  build.py            builds weekN/index.html from weekN/slides.md
  components.py       the ::: blocks you can use in slides (cards, dag-run, screenshot, …)
  theme/              deck.css (look, brand colours at the top) and deck.js (slide engine)
  README.md           cheat sheet: slide format and every component, with examples
reveal/               reveal.js version (build_reveal.py, adapter, README.md)
weekN/
  slides.md           the slides, speaker notes included
  diagrams/*.svg      one file per diagram
  assets/             screenshots, tool logos, saxion-logo.svg
  index.html          generated
```

## More

- How to write slides and use the components: [deck/README.md](deck/README.md)
- The reveal.js version: [reveal/README.md](reveal/README.md)
- Rebranding: change `--brand`, `--brand-x` and `--saxion-green` at the top of `deck/theme/deck.css`, then rebuild.
