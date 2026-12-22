# Continue: converting the DEM decks

These are the instructions for a code agent taking over this project. Read them first, then read `README.md`,
`deck/README.md` (the slide format) and `reveal/README.md`.

## The goal

The course *Data Engineering & MLOps* (Saxion) has five PowerPoint decks in the repo root:
`DEM-week1-Intro-Airflow.pptx` … `DEM-week5-MLFlow.pptx`. The `.pptx` files are git-ignored.

Each deck is converted to a locally hosted HTML presentation with better visuals. The deck is written in
Markdown (`weekN/slides.md`), and a Python script builds it. The teacher maintains the decks alone and edits only
`slides.md` and the SVG diagrams.

| Week | Topic | Status |
|---|---|---|
| 1 | Intro & Airflow | Done (39 slides) |
| 2 | Kafka | Done (22 slides), commit `3fd151d` |
| 3 | RustFS & DVC | **To do** |
| 4 | Spark | **To do** |
| 5 | MLflow | **To do** |

The next task is most likely week 3. Convert one week at a time, and only when the user asks for it.

## How the project works

- `deck/build.py weekN [--watch]` turns `weekN/slides.md` into one self-contained `weekN/index.html`.
  `deck/build.py new weekN` creates a starter folder.
- `reveal/build_reveal.py weekN` builds the reveal.js version from the same `slides.md` into
  `reveal/weekN/index.html`. It copies the assets too. reveal.js comes from `reveal/node_modules`, which is
  git-ignored; run `npm install` in `reveal/` if it is missing.
- Python venv: `deck/.venv` (markdown, pygments). Always run the scripts with `deck/.venv/bin/python`.
- Components (`::: name` … `:::`) live in `deck/components.py`. The styling is in `deck/theme/deck.css`, with the
  brand colours at the top. The engine is `deck/theme/deck.js`. The user edits these files too, so **read them
  before you change them** and never revert their changes.
- Preview: the launch config `dem-decks` (`.claude/launch.json`) serves the repo root on port 8765.
  Open `http://localhost:8765/weekN/`. Stop the server when you are done, because the user prefers that.

## Steps for converting a week (the way week 2 was done)

1. **Read the PowerPoint.** Use the pptx skill's `slide_text.py` for the text and the speaker notes. To see the
   pictures, unzip the file in the scratchpad and convert the images to PNG with `sips -s format png` (some are
   TIFF). Check for white shapes that cover part of a picture: they hide parts of it so the picture can be shown
   in steps.
2. **Plan the slides.** Use the same set-up as weeks 1 and 2:
   - a green cover (`style: green`, `::: cover`, `bg: pipes`, `kicker: Week N`, `logo: bottom-left`, and the
     week's tool logo as `image:`)
   - a "Today" slide with learning goals (`::: steps`) and the agenda (`::: agenda`)
   - the ML pipeline slide: copy `week2/diagrams/ml-pipeline.svg` and move the teal "TODAY" highlight to this
     week's step
   - a green cover per part
   - the content slides
   - a quick check (`::: cards 3 quiz`, with **short** answers and the details in the notes)
   - key takeaways (`::: steps 2`)
   - further reading
   - today's assignment
   - a green "Questions?" closing slide that names next week's topic
3. **Redraw every picture as an SVG** in `weekN/diagrams/`:
   - Use theme colours only, as `style="fill:var(--teal)"`. The available variables are `--teal`, `--teal-d`,
     `--teal-l`, `--teal-x`, `--ink`, `--ink-2`, `--ink-4`, `--paper`, `--mist`, `--muted`, `--grey`, `--grey-l`,
     `--coral(-l)`, `--amber(-l)` and `--green`.
   - **Every arrow marker id must be unique across the deck** (for example `tp-ah`), because all SVGs are inlined
     into one page.
   - `class="flow"` makes a moving dashed line. `<g class="frag">` makes a group appear on a click.
   - Don't mix SVG frags and text frags on one slide unless every frag has an explicit `data-f` number.
   - Don't copy third-party pictures or logos into a diagram; draw your own version.
4. **Write `slides.md`.**
   - Keep the original speaker notes, starting with `(Original notes)`.
   - Mark everything you add yourself with `[Draft]`: goals, quiz, takeaways and extra notes.
   - Don't invent details about assignments or deadlines. Write "Full instructions on **Brightspace**" instead.
   - Copy the logos: `weekN/assets/saxion-logo.svg` and the tool logo from `week1/assets/`
     (`logo-rustfs.png`, `logo-dvc.png`, `logo-spark.png` and `logo-mlflow.png` are all there).
5. **Build both versions** and check **every slide** in the browser pane at 1600×900:
   - Wait about 2.5 s after each slide change before you take a screenshot, because of the fade.
   - After a rebuild, use `location.reload()`, since changing only the hash doesn't reload the page.
   - Compare the number of click steps per slide in both versions with JavaScript. In the plain deck that is
     `.slide .frag`; in reveal it is `.reveal .slides > section .fragment`.
   - Look out for text that runs out of its box, labels that overlap, and lead text that wraps badly.
   - Reset the viewport with the `desktop` preset when you are done.
6. **Update `README.md`.** Change the week table row from "PowerPoint only" to a link to `weekN/slides.md`, and
   move the example `build.py new weekN` on to the next week.
7. **Commit** only when the user asks. Write a short English message, such as
   "Add Week N slides on …", and end it with the Co-Authored-By line.

## Working with this user

- Answer in English (the user writes in English), in plain words. Keep the summaries short.
- This runs in a Saxion pilot. Work only in this folder and use no real student data. Don't put passwords in
  code or open Saxion systems. Give a friendly tip only when something clearly doesn't fit those rules.
- The user likes to see options before a big visual change; for example, they chose from 3 options for
  `week1/diagrams/final-pipeline.svg`. For a normal conversion, just go ahead.
- Old or temporary files go to the Trash (`~/.Trash`), not `rm`.
- Untested so far: the reveal speaker view (S) and the PDF export (`?print-pdf`).

## Possible follow-ups (only on the user's request)

- Convert weeks 3, 4 and 5.
- Fill in the `[Draft]` notes and the assignment details once the user has them.
- Test the reveal speaker view and the PDF export.
