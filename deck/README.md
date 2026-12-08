# DEM decks: cheat sheet

You edit **`weekN/slides.md`**. The script turns it into `weekN/index.html` (one file, works offline).
Never edit `index.html` by hand: it is overwritten on every build.

## Commands

Run these from the `DEMLops` folder. The first time only:

```bash
python3 -m venv deck/.venv && deck/.venv/bin/pip install -r deck/requirements.txt
```

| What | Command |
|---|---|
| Build once | `deck/.venv/bin/python deck/build.py week1` |
| Rebuild on every save (refresh the browser to see it) | `deck/.venv/bin/python deck/build.py week1 --watch` |
| Start a new week | `deck/.venv/bin/python deck/build.py new week2` |
| Look at the deck | open `week1/index.html`, or serve the folder: `python3 -m http.server 8765` → http://localhost:8765/week1/ |

A reveal.js version is built from the same `slides.md`: see `reveal/README.md`.

When something is wrong, the build stops and says where: `slide 11 (slides.md line 240): unknown component "::: chipz"`.

Keys while presenting: ← → · **O** overview · **S** notes · **P** presenter window · **B** blackout · **L** laser · **F** fullscreen.

## Folder layout

```
deck/                    shared by all weeks
  build.py               the build script
  components.py          the ::: blocks below (one Python function each)
  theme/deck.css         all styling; brand colours at the top
  theme/deck.js          slide engine (navigation, presenter view, animations)
weekN/
  slides.md              ← you edit this
  diagrams/*.svg         one file per diagram
  assets/*.png           screenshots, logos (saxion-logo.svg goes here)
  index.html             generated
```

## Slides

The file starts with the deck settings. Then every slide starts with `---`.
Settings for a slide go between two `---` lines; a slide without settings starts with `---` `---`.

```markdown
---
deck: DEM · Week 1 — Intro & Airflow
agenda: org=Organization | p1=Part 1 · Data & MLOps | p2=Part 2 · Airflow | as=Assignments
---

---
section: p1          which agenda item is lit in the footer (carries over to the next slides)
style: tint          dark | tint | green (Saxion green) — leave out for white
---
## Slide title

Normal **Markdown**: bold, *highlight* (teal), `code`, [links](https://…), tables, images.

- A bullet
+ A bullet that appears on click
    - A sub-bullet (indent 4 spaces)

A paragraph with a class {.lead}

Notes:
Speaker notes, until the end of the slide. Shown with S and in the presenter window.

---
---
## Next slide
```

| You write | You get |
|---|---|
| `*word*` | teal highlight (not italic; use `<i>…</i>` for italic) |
| `+ item` | bullet revealed on click |
| `text {.frag}` | any paragraph or heading revealed on click |
| `text {.frag data-hl=".pa"}` | revealed on click, and lights up elements with class `pa` (e.g. in a diagram) |
| `## Title {.tight}` | less space under the title |
| `![[diagrams/x.svg]]` | the diagram file, inlined (so it animates and follows the theme colours) |
| `![[diagrams/x.svg|w-80 mt-m]]` | same, with extra classes |
| `![Alt text](assets/x.png)` | an image |
| ` ```python ` … ` ``` ` | highlighted code block |
| `<b class="coral">…</b>` | raw HTML always works as an escape hatch |

Useful classes: `lead` (big grey intro text) · `kicker` (small caps label) · `muted` · `small` · `mid` ·
`caption` · `coral` · `mt-s` `mt-m` `mt-l` `mt-xl` (space above) · `huge` / `size-m` (on `#` titles) · `statement` (on a `##` that is a big quote).

Entrance animations are automatic: every block on a slide, every card and every bullet rises in turn.

## Components

A component is a block between `::: name` and `:::`. They can be nested.
Options come first as `key: value` lines; then the content.

### cover: title, section and closing slides

```markdown
---
style: dark
---
::: cover
bg: pipes                     background pipeline art (optional)
kicker: Week 1
logo: bottom-left             bottom-left | top-right | below (Saxion logo)
image: assets/logo-airflow.png   picture on the right (optional)

# Data Engineering<br>& MLOps

Introduction & Apache Airflow {.lead}
:::
```

### row / col / box: layout

```markdown
::: row middle               middle = centre vertically; full = full height
::: col 3                    a number = relative width (3 : 2 here)
Left side text
:::
::: col 2 card flat          extra words become classes
Right side in a grey card
:::
:::

::: box card inv             a plain block with classes (card, inv, flat, sticker, relative, …)
Not a <s>processing tool</s>, but a **pipeline orchestration platform**
:::
```

### cards: grid of cards

```markdown
::: cards 3                   3 equal columns; or widths like `1 1 2`
- kicker: Week 2
  ### Kafka
  Ingestion
- icon: bank                  icon: bank card cart ticket file sun dashboard
  ### ATMs
- logo: assets/logo-dvc.png   logo on the left (tool card)
  class: outline              classes: inv flat brand outline center good bad
  ### DVC
- letter: E                   big letter (ETL slide)
  ### Extract
- art: dice                   art: dice quake
  ### Dice game
- num: 1                      numbered quiz card…
  answer: → ELT               …with an answer revealed on click
  Sensor data is copied **raw** into a data lake.
- kicker: Graph A
  verdict: ok                 ok (✓) or no (✕), shown with the answer
  answer: **Valid.** Branches may split and join again.

  ![[diagrams/quiz-graph-a.svg]]
- frag: yes                   the card appears on click
  ### Fetch
:::
```
Grid options after the number: `tight` (small gaps), `plain` (no card background), `big` (more padding), `quiz`, `frag` (whole grid on one click), `mt-l`.

### steps: numbered rows

```markdown
::: steps 2                   leave out 2 for one column
A data pipeline **moves and transforms** data
**ETL, ELT, EtLT**: the order of the steps is a design choice
:::
```

### chips, patterns, flow, callout

```markdown
::: chips white               stack = one per line; white = white chips
- Cleaning
- …and many more {.ghost}
:::

::: patterns                  [X] = dark letter, lowercase = small letter
E [T] L   | **ETL**  | transform before loading
E t L [T] | **EtLT** | light clean-up first, heavy transform later
:::

::: flow
note: What will the weather be like next week?
sun Weather API -> dashboard Dashboard
:::

::: box relative
![[diagrams/ml-pipeline.svg]]

::: callout                   appears on click, centred on top of the box
![Airflow](assets/logo-airflow.png) orchestrates every step
:::
:::
```

### Airflow components

~~~markdown
::: dag-run                   tasks change state automatically (q r s f u t =
tasks: fetch, clean, push     queued running success failed upstream_failed up_for_retry)
seq: qqq,rqq,sqq,srq,stq,srq,sfu
ms: 1700                      time per step (default 1100)
captions: A new run starts|fetch is running|…   one caption per step (optional)
:::

::: legend all                colour key; leave out `all` for just queued/running/success
:::

::: cron 0 0 * * *
= every day at *00:00*
:::

::: code-graph
title: DAG · weather_dashboard
nodes: fetch_forecast, clean_forecast
note: Text under the graph

```python
# @step dag                   each click lights up a part of the code and of the graph:
import requests               dag = the whole DAG, edges = the arrows, or a node name
# @step fetch_forecast
    @task
    def fetch_forecast(): ...
```
:::

::: screenshot
src: assets/airflow-ui-dags.png
url: localhost:8080/dags
alt: Airflow UI listing DAGs

1. 25.7% 20.7% 420x44 | Filter DAGs by the state of their last run
2. 10.7% 64.5% 80x40 | Schedule as a cron expression
:::
~~~
For a screenshot callout: `x% y%` is the centre of the box (percent of the image), `WxH` its size in pixels.
Tip: keep `--watch` running and nudge the numbers until the box sits right.

## Diagrams

Diagrams are plain SVG files in `weekN/diagrams/`. Draw or edit them in any editor (Figma, Inkscape, VS Code).
To follow the theme, colour shapes with the theme variables instead of fixed colours:
`style="fill:var(--teal)"`, `style="stroke:var(--ink)"`. Main variables: `--teal` (= brand), `--teal-d`, `--teal-l`,
`--teal-x`, `--ink`, `--ink-2`, `--paper`, `--mist`, `--muted`, `--text`, `--coral`, `--amber`, `--green`.

Extras inside a diagram: `class="frag" data-f="1"` on a `<g>` makes that group appear on click 1;
`class="flow"` on a path makes it a moving dashed line.

## Rebranding

Edit the top of `deck/theme/deck.css`: `--brand` (main colour; darker and lighter tints follow automatically) and
`--brand-x` (bright accent on dark slides). Rebuild every week to apply it. The Saxion logo is `weekN/assets/saxion-logo.svg`.

## Adding a component

Add a function to `deck/components.py` that takes `(args, body, ctx)` and returns HTML, and register it in
`COMPONENTS` at the bottom. Useful helpers: `take_opts(body)` (leading `key: value` lines), `items(body)` (`- ` items),
`ctx.md(text)` / `ctx.inline(text)` (render Markdown), `ctx.check(path)` (error if a file is missing).
Put its styling in `deck/theme/deck.css` under "Components".
