# reveal.js version of the DEM decks

The same slides as the plain deck, presented with [reveal.js](https://revealjs.com).
There is **one source**: you still edit `weekN/slides.md` (see `deck/README.md`). This folder only
builds a second output from it, so the two versions never drift apart.

## Commands

Run these from the `DEMLops` folder. The first time only (gets reveal.js into `reveal/node_modules/`):

```bash
cd reveal && npm install && cd ..
```

| What | Command |
|---|---|
| Build | `deck/.venv/bin/python reveal/build_reveal.py week1` |
| Rebuild on every save | `deck/.venv/bin/python reveal/build_reveal.py week1 --watch` |
| Look at it | open `reveal/week1/index.html` |

The output `reveal/weekN/index.html` is one self-contained file (reveal.js, theme and slides inlined) next to a
copy of `weekN/assets/`, so it works offline. Don't edit anything in `reveal/weekN/`: it is regenerated.

## Keys (reveal.js)

← → or space · **Esc / O** overview · **S** speaker view (notes, timer, next slide) · **B** or **.** blackout ·
**F** fullscreen · **?** all shortcuts. Print to PDF: add `?print-pdf` to the URL and print from Chrome.

Differences from the plain deck: no laser pointer (L), and the URL looks like `#/5` instead of `#5`.

## Files

| File | What it does |
|---|---|
| `build_reveal.py` | renders `slides.md` with `deck/build.py` and wraps it in a reveal.js page |
| `adapter.js` | translates the deck's conventions to reveal.js: click steps (`.frag`, `data-f`), highlights (`data-hl`), task-state animations, footer, Saxion logo |
| `adapter.css` | the few style fixes where reveal.js and `deck/theme/deck.css` meet. reveal.js's own CSS is loaded in a lower-priority CSS layer, so the DEM theme always wins |
| `package.json` | pins reveal.js (6.0.2) |

reveal.js settings (size, controls, progress bar, …) are in `CONFIG` at the top of `build_reveal.py`.
