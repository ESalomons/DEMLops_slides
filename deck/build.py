#!/usr/bin/env python3
"""Build a DEM slide deck from Markdown.

    python deck/build.py week1            build week1/index.html from week1/slides.md
    python deck/build.py week1 --watch    rebuild on every save (then refresh the browser)
    python deck/build.py new week2        start a new deck in week2/

The output is one self-contained index.html (CSS and JS inlined), so it opens
offline by double-clicking it. See deck/README.md for the slide format.
"""
import argparse
import html as H
import importlib
import json
import re
import sys
import time
from pathlib import Path

import markdown

DECK = Path(__file__).resolve().parent          # .../DEMLops/deck
ROOT = DECK.parent                              # .../DEMLops
THEME = DECK / 'theme'
sys.path.insert(0, str(DECK))
import components                               # noqa: E402

BuildError = components.BuildError
SLIDE_KEYS = {'section', 'style', 'class'}
DECK_KEYS = {'deck', 'agenda'}
STYLES = {'dark', 'tint', 'green'}
HEADER = re.compile(r'^([a-z][a-z-]*):\s*(.*)$')
MD_EXT = ['attr_list', 'tables', 'sane_lists']


# ---------------------------------------------------------------- parsing
def split_slides(src):
    """Return [(line_no, headers, body)] for every `---` block in slides.md."""
    lines = src.split('\n')
    i = 0
    while i < len(lines) and lines[i].strip() != '---':
        if lines[i].strip() and not lines[i].lstrip().startswith('<!--'):
            raise BuildError(f'line {i + 1}: text before the first "---"')
        i += 1
    out = []
    while i < len(lines):
        start = i + 1
        i += 1
        hdr = {}
        while i < len(lines) and HEADER.match(lines[i]):
            k, v = HEADER.match(lines[i]).groups()
            hdr[k] = v.strip()
            i += 1
        if i < len(lines) and lines[i].strip() == '---':
            i += 1                                  # closing --- of the header block
        body, fence = [], False
        while i < len(lines) and (fence or lines[i].strip() != '---'):
            if lines[i].lstrip().startswith('```'):
                fence = not fence
            body.append(lines[i])
            i += 1
        out.append((start, hdr, '\n'.join(body)))
    return out


class Ctx:
    """What components get as `ctx`: Markdown rendering, file checks, deck settings."""

    def __init__(self, folder, agenda):
        self.dir = folder
        self.agenda = agenda
        self.stash = {}

    # --- helpers for components
    def check(self, path):
        if not (self.dir / path).is_file():
            raise BuildError(f'file not found: {self.dir.name}/{path}')

    def theme_file(self, name):
        return (THEME / name).read_text(encoding='utf-8')

    def inline(self, text):
        out = self.md(text).strip()
        if out.startswith('<p>') and out.endswith('</p>') and out.count('<p>') == 1:
            out = out[3:-4]
        return out

    # --- Markdown with the deck extras
    def token(self, html):
        key = f'ZZSTASH{len(self.stash)}ZZ'
        self.stash[key] = html
        return f'\n{key}\n'

    def blocks(self, text):
        """Replace ::: components and ``` code blocks by placeholders."""
        lines, out, i = text.split('\n'), [], 0
        while i < len(lines):
            ln = lines[i]
            if ln.lstrip().startswith('```'):
                j = i + 1
                while j < len(lines) and not lines[j].lstrip().startswith('```'):
                    j += 1
                if j == len(lines):
                    raise BuildError('a ``` code block is never closed')
                code = '\n'.join(lines[i + 1:j])
                hl = components.code_html(code + '\n', ln.strip()[3:].strip() or 'text').rstrip('\n')
                out.append(self.token(f'<pre class="code">{hl}</pre>'))
                i = j + 1
                continue
            m = re.match(r'^:::\s*([\w-]+)(.*)$', ln)
            if m:
                name, args = m.group(1), m.group(2).strip()
                depth, j, fence = 1, i + 1, False
                while j < len(lines):
                    l = lines[j]
                    if l.lstrip().startswith('```'):
                        fence = not fence
                    elif not fence:
                        if re.match(r'^:::\s*[\w-]+', l):
                            depth += 1
                        elif l.strip() == ':::':
                            depth -= 1
                            if depth == 0:
                                break
                    j += 1
                if depth:
                    raise BuildError(f'"::: {name}" is never closed with ":::"')
                fn = components.COMPONENTS.get(name)
                if not fn:
                    raise BuildError(f'unknown component "::: {name}" (known: {", ".join(sorted(components.COMPONENTS))})')
                try:
                    out.append(self.token(fn(args, '\n'.join(lines[i + 1:j]), self)))
                except BuildError as e:
                    raise BuildError(f'in "::: {name}": {e}') from None
                except (KeyError, IndexError, ValueError) as e:
                    raise BuildError(f'in "::: {name}": missing or bad option {e}') from None
                i = j + 1
                continue
            if ln.strip() == ':::':
                raise BuildError('":::" without a matching "::: name" above it')
            out.append(ln)
            i += 1
        return '\n'.join(out)

    def diagram(self, m):
        path, cls = m.group(1).strip(), (m.group(2) or '').replace(',', ' ').strip()
        self.check(path)
        svg = (self.dir / path).read_text(encoding='utf-8')
        svg = re.sub(r'<\?xml[^>]*\?>\s*', '', svg).strip()
        if cls:
            if 'class="diagram' in svg:
                svg = svg.replace('class="diagram', f'class="diagram {cls}', 1)
            else:
                svg = svg.replace('<svg', f'<svg class="diagram {cls}"', 1)
        return self.token(svg)

    def md(self, text):
        text = self.blocks(text)
        # `+ item` = bullet that appears on click
        text = re.sub(r'^(\s*)\+ ', r'\1- ⟦frag⟧', text, flags=re.M)
        # `![[diagrams/x.svg|classes]]` = include an SVG file inline
        text = re.sub(r'!\[\[([^\]|]+)(?:\|([^\]]*))?\]\]', self.diagram, text)
        # `Some paragraph {.lead}` -> attribute list on its own line (what Markdown expects)
        text = re.sub(r'^(?![#|!\-+ ])(.*\S)[ \t]+\{([.#][^}\n]*)\}[ \t]*$', r'\1\n{: \2}', text, flags=re.M)
        html = markdown.markdown(text, extensions=MD_EXT)
        html = re.sub(r'<li>(\s*<p>)?⟦frag⟧', lambda m: '<li class="frag">' + (m.group(1) or ''), html)
        for _ in range(5):
            keys = [k for k in self.stash if k in html]
            if not keys:
                break
            for k in keys:
                html = html.replace(f'<p>{k}</p>', self.stash[k]).replace(k, self.stash[k])
        return html


# ---------------------------------------------------------------- building
def render(folder):
    """Turn folder/slides.md into slide HTML. Used by this script and by reveal/build_reveal.py.
    Returns (title, agenda, [section html], warnings). Raises BuildError with all problems."""
    src_file = folder / 'slides.md'
    if not src_file.is_file():
        raise BuildError(f'{src_file} not found')
    blocks = split_slides(src_file.read_text(encoding='utf-8'))
    if not blocks or 'deck' not in blocks[0][1]:
        raise BuildError('slides.md must start with a settings block containing "deck: <title>"')
    _, cfg, _ = blocks.pop(0)
    for k in cfg:
        if k not in DECK_KEYS:
            raise BuildError(f'unknown deck setting "{k}:" (known: {", ".join(sorted(DECK_KEYS))})')
    agenda = []
    for part in filter(None, (p.strip() for p in cfg.get('agenda', '').split('|'))):
        key, _, label = part.partition('=')
        agenda.append((key.strip(), label.strip()))
    ids = [a[0] for a in agenda]

    ctx = Ctx(folder, agenda)
    errors, warnings, out = [], [], []
    section = None
    for n, (line, hdr, body) in enumerate(blocks, 1):
        where = f'slide {n} (slides.md line {line})'
        try:
            for k in hdr:
                if k not in SLIDE_KEYS:
                    raise BuildError(f'unknown slide setting "{k}:" (known: {", ".join(sorted(SLIDE_KEYS))})')
            section = hdr.get('section', section)
            if section and section not in ids:
                raise BuildError(f'section "{section}" is not in the agenda ({", ".join(ids)})')
            style = hdr.get('style', '')
            if style and style not in STYLES:
                raise BuildError(f'style must be one of: {", ".join(sorted(STYLES))}')
            parts = re.split(r'^Notes:[ \t]*', body, maxsplit=1, flags=re.M)
            inner = ctx.md(parts[0])
            notes = parts[1].strip() if len(parts) > 1 else ''
            for ref in re.findall(r'(?:src|href)="([^"#:]+)"', inner):
                ctx.check(ref)
            if not re.search(r'<h[12][\s>]', inner):
                warnings.append(f'{where}: no "#" or "##" title')
            cls = ' '.join(filter(None, ['slide', style, hdr.get('class', '')]))
            attrs = f' data-section="{section}"' if section else ''
            if notes:
                attrs += f' data-notes="{H.escape(notes, quote=True)}"'
            out.append(f'<!-- ===== {n} ===== -->\n<section class="{cls}"{attrs}>\n{inner}\n</section>')
        except BuildError as e:
            errors.append(f'{where}: {e}')
    if errors:
        raise BuildError('\n'.join(errors))
    return cfg['deck'], agenda, out, warnings


def build(folder):
    """Build folder/index.html. Returns (slide count, warnings). Raises BuildError with all problems."""
    title, agenda, out, warnings = render(folder)
    css = (THEME / 'deck.css').read_text(encoding='utf-8')
    js = (THEME / 'deck.js').read_text(encoding='utf-8')
    agenda_js = json.dumps([{'id': k, 'label': v} for k, v in agenda], ensure_ascii=False)
    page = f'''<!DOCTYPE html>
<!-- GENERATED by deck/build.py: do not edit this file. Edit slides.md and rebuild. -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{H.escape(title)}</title>
<style>
{css}
</style>
</head>
<body>
<main id="stage"><div id="deck">

{chr(10).join(out)}

</div></main>
<script>window.DECK_AGENDA = {agenda_js};</script>
<script>
{js}
</script>
</body>
</html>
'''
    (folder / 'index.html').write_text(page, encoding='utf-8')
    return len(out), warnings


def run(folder):
    t = time.time()
    try:
        n, warnings = build(folder)
    except BuildError as e:
        print(f'\n✗ {folder.name}: build failed\n  ' + str(e).replace('\n', '\n  '), flush=True)
        return False
    for w in warnings:
        print(f'  ! {w}')
    print(f'✓ {folder.name}/index.html: {n} slides ({(time.time() - t) * 1000:.0f} ms)', flush=True)
    return True


def watch(folder):
    def stamp():
        files = [folder / 'slides.md', *folder.glob('diagrams/*'), *THEME.glob('*'), DECK / 'components.py']
        return {f: f.stat().st_mtime for f in files if f.exists()}
    seen = stamp()
    print(f'watching {folder.name}/ (Ctrl+C to stop)')
    while True:
        time.sleep(0.4)
        now = stamp()
        if now != seen:
            seen = now
            importlib.reload(components)
            global BuildError
            BuildError = components.BuildError
            run(folder)


STARTER = '''---
deck: DEM · {name}
agenda: org=Organization | p1=Part 1 | as=Assignments
---

---
style: dark
---
::: cover
bg: pipes
kicker: {name}
logo: bottom-left

# Title of this week

Subtitle {{.lead}}
:::

Notes:
What to say on the title slide.

---
section: org
---
## First slide

- A point
+ A point that appears on click

Notes:
Speaker notes for this slide.
'''


def new(name):
    folder = ROOT / name
    if folder.exists():
        sys.exit(f'{folder} already exists')
    (folder / 'diagrams').mkdir(parents=True)
    (folder / 'assets').mkdir()
    (folder / 'slides.md').write_text(STARTER.format(name=name.capitalize()), encoding='utf-8')
    print(f'created {name}/slides.md, {name}/diagrams/ and {name}/assets/')
    run(folder)


def main():
    ap = argparse.ArgumentParser(description='Build a DEM slide deck from slides.md')
    ap.add_argument('folder', help='week folder, e.g. week1 (or: new week2)')
    ap.add_argument('name', nargs='?', help='with "new": the folder to create')
    ap.add_argument('--watch', action='store_true', help='rebuild whenever a file changes')
    a = ap.parse_args()
    if a.folder == 'new':
        if not a.name:
            sys.exit('usage: python deck/build.py new week2')
        return new(a.name)
    folder = Path(a.folder)
    if not folder.is_dir():
        folder = ROOT / a.folder
    folder = folder.resolve()
    ok = run(folder)
    if a.watch:
        try:
            watch(folder)
        except KeyboardInterrupt:
            print()
    elif not ok:
        sys.exit(1)


if __name__ == '__main__':
    main()
