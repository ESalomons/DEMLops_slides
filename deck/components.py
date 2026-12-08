"""Slide components for the DEM decks.

A component is written in slides.md as

    ::: name arguments
    option: value          <- optional `key: value` lines first
    body text / items
    :::

and is rendered by the function of the same name in COMPONENTS below.
Every function gets (args, body, ctx) and returns HTML.
See deck/README.md for an example of each one.
"""
import html as H
import re

from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name


class BuildError(Exception):
    pass


# ---------------------------------------------------------------- helpers
OPT = re.compile(r'^([a-z][a-z-]*):\s?(.*)$')


def take_opts(text):
    """Split leading `key: value` lines off a block body."""
    lines = text.strip('\n').split('\n')
    opts, i = {}, 0
    while i < len(lines) and OPT.match(lines[i]):
        k, v = OPT.match(lines[i]).groups()
        opts[k] = v.strip()
        i += 1
    return opts, '\n'.join(lines[i:])


def items(text):
    """Split a body into `- ` items; continuation lines may be indented by 2 spaces."""
    out, cur = [], None
    for ln in text.strip('\n').split('\n'):
        if ln.startswith('- '):
            cur = [ln[2:]]
            out.append(cur)
        elif cur is not None:
            cur.append(ln[2:] if ln.startswith('  ') else ln)
        elif ln.strip():
            raise BuildError(f'expected a "- " item, got: {ln.strip()}')
    return ['\n'.join(c) for c in out]


def code_html(code, lang='python'):
    try:
        lexer = get_lexer_by_name(lang, stripnl=False)
    except Exception:
        lexer = get_lexer_by_name('text', stripnl=False)
    return highlight(code, lexer, HtmlFormatter(nowrap=True))


def arrow(direction='right'):
    if direction == 'down':
        return '<svg class="arrow-down" width="20" height="44" viewBox="0 0 20 44"><path d="M10,4 V36 M3,30 L10,40 L17,30"/></svg>'
    return '<svg class="arrow-right" width="90" height="20" viewBox="0 0 90 20"><path d="M10,10 H76 M70,3 L82,10 L70,17"/></svg>'


ICONS = {
    'bank': '<path d="M3 10l9-6 9 6M5 10v8M9 10v8M15 10v8M19 10v8M3 20h18"/>',
    'card': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 10h18M7 15h4"/>',
    'cart': '<path d="M3 4h2l2.4 10.2a1 1 0 0 0 1 .8h8.8a1 1 0 0 0 1-.8L20 7H6"/><circle cx="9" cy="19" r="1.5"/><circle cx="17" cy="19" r="1.5"/>',
    'ticket': '<path d="M4 6h16v4a2 2 0 0 0 0 4v4H4v-4a2 2 0 0 0 0-4z"/><path d="M14 6v12" stroke-dasharray="2 2"/>',
    'file': '<path d="M6 3h9l4 4v14H6zM15 3v4h4M9 12h7M9 16h7"/>',
    'sun': '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    'dashboard': '<rect x="3" y="4" width="18" height="14" rx="2"/><path d="M7 14v-3M11 14V8M15 14v-5M8 21h8"/>',
}

ART = {
    'dice': '<svg class="art" viewBox="0 0 120 120" width="120" height="120"><rect x="10" y="10" width="100" height="100" rx="22" style="fill:var(--ink)"/><g style="fill:var(--teal-x)"><circle cx="38" cy="38" r="9"/><circle cx="82" cy="38" r="9"/><circle cx="60" cy="60" r="9"/><circle cx="38" cy="82" r="9"/><circle cx="82" cy="82" r="9"/></g></svg>',
    'quake': '<svg class="art" viewBox="0 0 240 120" width="240" height="120"><rect x="0" y="10" width="240" height="100" rx="22" style="fill:var(--coral-l)"/><polyline style="fill:none;stroke:var(--coral)" stroke-width="5" stroke-linejoin="round" points="14,60 60,60 72,40 84,82 96,22 110,98 124,30 136,74 148,52 160,60 226,60"/></svg>',
}


def icon(name):
    if name not in ICONS:
        raise BuildError(f'unknown icon "{name}" (known: {", ".join(ICONS)})')
    return f'<div class="ico"><svg viewBox="0 0 24 24">{ICONS[name]}</svg></div>'


def classes(args):
    return ' '.join(a for a in args.split() if not a.isdigit())


# ---------------------------------------------------------------- components
def cover(args, body, ctx):
    """Title, section and closing slides (use with `style: dark`)."""
    o, rest = take_opts(body)
    bg = ctx.theme_file('title-bg.svg') if o.get('bg') == 'pipes' else ''
    kicker = f'<div class="kicker">{H.escape(o["kicker"])}</div>' if 'kicker' in o else ''
    logo = o.get('logo', '')
    logo_in = '<div data-brand-logo class="logo-inline"></div>' if logo == 'below' else ''
    logo_abs = f'<div data-brand-logo class="logo-{logo}"></div>' if logo in ('bottom-left', 'top-right') else ''
    image = ''
    if 'image' in o:
        ctx.check(o['image'])
        image = f'<div class="cover-image"><img src="{o["image"]}" alt=""></div>'
    return (f'<div class="cover {classes(args)}">'
            + (f'<div class="title-bg">{bg}</div>' if bg else '')
            + f'<div class="cover-text stagger">{kicker}{ctx.md(rest)}{logo_in}</div>{image}{logo_abs}</div>')


CARD_OPTS = ['kicker', 'class', 'icon', 'logo', 'art', 'num', 'letter', 'frag', 'answer', 'verdict']


def cards(args, body, ctx):
    """A grid of cards. Args: number of columns, or relative widths (`1 1 2`)."""
    nums = [a for a in args.split() if a.isdigit()]
    extra = classes(args)
    if len(nums) == 1:
        grid = f'class="cards cols-{nums[0]} stagger {extra}"'
    else:
        grid = f'class="cards stagger {extra}" style="--cols:{" ".join(n + "fr" for n in nums)}"'
    out, step = [], 0
    for it in items(body):
        o, rest = take_opts(it)
        for key in o:
            if key not in CARD_OPTS:
                raise BuildError(f'unknown card option "{key}:" (known: {", ".join(CARD_OPTS)})')
        cls = ['card'] + o.get('class', '').split()
        attrs = ''
        if 'frag' in o:
            cls.append('frag')
            if o['frag'].isdigit():
                attrs = f' data-f="{o["frag"]}"'
        head = ''
        if 'logo' in o:
            ctx.check(o['logo'])
            cls.append('tool')
            head += f'<img src="{o["logo"]}" alt="">'
        if 'icon' in o:
            head += icon(o['icon'])
        if 'art' in o:
            if o['art'] not in ART:
                raise BuildError(f'unknown art "{o["art"]}" (known: {", ".join(ART)})')
            head += ART[o['art']]
        if 'num' in o:
            head += f'<div class="num">{H.escape(o["num"])}</div>'
        if 'letter' in o:
            head += f'<div class="big-letter">{H.escape(o["letter"])}</div>'
        inner = (f'<div class="kicker">{ctx.inline(o["kicker"])}</div>' if 'kicker' in o else '') + ctx.md(rest)
        if 'answer' in o:
            step += 1
            if 'verdict' in o:
                mark = '✓' if o['verdict'] == 'ok' else '✕'
                inner += (f'<div class="frag" data-f="{step}"><span class="q-badge {o["verdict"]}">{mark}</span>'
                          f'<p class="small">{ctx.inline(o["answer"])}</p></div>')
            else:
                inner += f'<div class="q-ans frag" data-f="{step}">{ctx.inline(o["answer"])}</div>'
        out.append(f'<div class="{" ".join(cls)}"{attrs}>{head}<div class="card-body">{inner}</div></div>')
    return f'<div {grid}>' + ''.join(out) + '</div>'


def steps(args, body, ctx):
    """Numbered rows (goals, takeaways). Arg `2` = two columns."""
    lines = [re.sub(r'^\s*(\d+\.|-)\s+', '', ln) for ln in body.strip().split('\n') if ln.strip()]
    cols = 'cols-2' if '2' in args.split() else ''
    rows = ''.join(f'<div class="step"><span class="num">{i}</span><p>{ctx.inline(t)}</p></div>'
                   for i, t in enumerate(lines, 1))
    return f'<div class="steps stagger {cols} {classes(args)}">{rows}</div>'


def row(args, body, ctx):
    """Side-by-side columns; put `::: col` blocks inside."""
    return f'<div class="row stagger {classes(args)}">{ctx.md(body)}</div>'


def col(args, body, ctx):
    """A column inside a row. Args: optional weight (`2`) and extra classes (`card flat`)."""
    nums = [a for a in args.split() if a.isdigit()]
    weight = f' f{nums[0]}' if nums else ''
    return f'<div class="col{weight} {classes(args)}">{ctx.md(body)}</div>'


def box(args, body, ctx):
    """A plain container with classes, e.g. `::: box card inv`."""
    return f'<div class="{classes(args)}">{ctx.md(body)}</div>'


def callout(args, body, ctx):
    """A box revealed on click, centred over the slide."""
    return f'<div class="callout frag {classes(args)}">{ctx.md(body)}</div>'


def chips(args, body, ctx):
    """Pill-shaped labels. Args: `stack` (vertical), `white`. End an item with {.ghost} for a faded chip."""
    out = ''
    for t in items(body):
        m = re.search(r'\s*\{\.([\w-]+)\}\s*$', t)
        cls = f' {m.group(1)}' if m else ''
        t = t[:m.start()] if m else t
        out += f'<span class="chip{cls}">{ctx.inline(t)}</span>'
    return f'<div class="chips stagger {classes(args)}">{out}</div>'


def patterns(args, body, ctx):
    """ETL-style letter rows: `E [T] L | **ETL** | description`. [X] = dark letter, lowercase = small."""
    rows = []
    for ln in [l for l in body.strip().split('\n') if l.strip()]:
        parts = [p.strip() for p in ln.split('|')]
        letters = ''
        for tok in parts[0].split():
            dark = tok.startswith('[')
            ch = tok.strip('[]')
            cls = 'letter' + (' dk' if dark else '') + (' sm' if ch.islower() else '')
            letters += f'<span class="{cls}">{H.escape(ch)}</span>'
        label = ctx.inline(parts[1]) if len(parts) > 1 else ''
        desc = ctx.inline(parts[2]) if len(parts) > 2 else ''
        rows.append(f'<div class="pattern frag">{letters}<span class="pat">{label}<br><span class="muted">{desc}</span></span></div>')
    return '<div class="patterns">' + ''.join(rows) + '</div>'


def flow(args, body, ctx):
    """Inline chain of boxes: `sun Weather API -> dashboard Dashboard` (first word may be an icon).
    Option `note:` adds grey text after the chain."""
    o, rest = take_opts(body)
    parts = [p.strip() for p in rest.strip().split('->')]
    out = []
    for i, p in enumerate(parts):
        word, _, rest = p.partition(' ')
        ic = f'<svg class="flow-ico ico-{word}" viewBox="0 0 24 24">{ICONS[word]}</svg>' if word in ICONS else ''
        text = rest if ic else p
        out.append(f'<div class="node">{ic}{ctx.inline(text)}</div>')
        if i < len(parts) - 1:
            out.append('<svg class="flow-arrow" width="120" height="20" viewBox="0 0 120 20"><path class="flow" d="M0,10 H110"/><path d="M104,3 L116,10 L104,17"/></svg>')
    if 'note' in o:
        out.append(f'<p class="flow-note">{ctx.inline(o["note"])}</p>')
    return f'<div class="flowrow stagger {classes(args)}">' + ''.join(out) + '</div>'


def dag_run(args, body, ctx):
    """Animated task states. Options: tasks, seq, ms, captions (one per step, split by |)."""
    o, _ = take_opts(body)
    tasks = [t.strip() for t in o['tasks'].split(',')]
    seq = o['seq'].replace(' ', '')
    for s in seq.split(','):
        if len(s) != len(tasks) or set(s) - set('qrsfut'):
            raise BuildError(f'dag-run seq step "{s}" must have {len(tasks)} letters from q r s f u t')
    nodes = arrow().join(f'<div class="node task">{H.escape(t)}</div>' for t in tasks)
    ms = f' data-ms="{o["ms"]}"' if 'ms' in o else ''
    out = f'<div class="dag-run" data-seq="{seq}"{ms}>{nodes}</div>'
    if 'captions' in o:
        out += f'<div class="card flat run-caption"><p data-seq-caption="{H.escape(o["captions"])}">&nbsp;</p></div>'
    return out


def legend(args, body, ctx):
    """Colour key for Airflow task states. Arg `all` adds the failure states."""
    states = ['queued', 'running', 'success']
    if 'all' in args.split():
        states += ['up_for_retry', 'failed', 'upstream_failed']
    return f'<div class="legend {classes(args)}">' + ''.join(
        f'<span class="lg"><i class="st-{s}"></i>{s}</span>' for s in states) + '</div>'


def agenda(args, body, ctx):
    """Numbered list of the deck's agenda (from the `agenda:` line at the top of slides.md)."""
    rows = ''.join(f'<li><span class="mono">{i:02d}</span>{H.escape(label)}</li>'
                   for i, (_, label) in enumerate(ctx.agenda, 1))
    return f'<ol class="agenda-list">{rows}</ol>'


def code_graph(args, body, ctx):
    """Code on the left, DAG on the right. In the code, a line `# @step <target>` starts a
    click-step that lights up <target>: a node name, `dag` or `edges`."""
    o, rest = take_opts(body)
    m = re.search(r'```(\w+)?\n(.*?)```', rest, re.S)
    if not m:
        raise BuildError('code-graph needs a ``` code block')
    lang, code = m.group(1) or 'python', m.group(2)
    nodes = [n.strip() for n in o.get('nodes', '').split(',') if n.strip()]
    target = {'dag': '.cg-dag', 'edges': '.cg-edge'}
    blocks, cur, sel = [], [], None
    for ln in code.split('\n'):
        mm = re.match(r'\s*# @step (\S+)\s*$', ln)
        if mm:
            if cur:
                blocks.append((sel, '\n'.join(cur)))
            name = mm.group(1)
            if name not in target and name not in nodes:
                raise BuildError(f'code-graph: unknown step target "{name}"')
            sel, cur = target.get(name, f'.cg-n-{name}'), []
        else:
            cur.append(ln)
    if cur:
        blocks.append((sel, '\n'.join(cur).rstrip('\n')))
    pre = ''
    for k, (sel, c) in enumerate(blocks):
        hl = code_html(c + '\n', lang)
        if k == len(blocks) - 1:
            hl = hl.rstrip('\n')
        pre += f'<span class="blk frag dim" data-hl="{sel}">{hl}</span>' if sel else f'<span class="blk">{hl}</span>'
    graph = arrow('down').replace('class="arrow-down"', 'class="arrow-down cg-edge lit-target"').join(
        f'<div class="node lit-target cg-n-{n}">{H.escape(n)}</div>' for n in nodes)
    title = f'<div class="kicker">{H.escape(o["title"])}</div>' if 'title' in o else ''
    note = f'<p class="muted small">{ctx.inline(o["note"])}</p>' if 'note' in o else ''
    return (f'<div class="code-graph"><pre class="code">{pre.rstrip()}</pre>'
            f'<div class="cg-side"><div class="cg-dag lit-target">{title}{graph}</div>{note}</div></div>')


def screenshot(args, body, ctx):
    """Browser-framed screenshot. Options: src, url, alt. Items: `1. x% y% WxH | text` callouts."""
    o, rest = take_opts(body)
    ctx.check(o['src'])
    anns, notes = '', ''
    for ln in [l for l in rest.strip().split('\n') if l.strip()]:
        m = re.match(r'(\d+)\.\s+([\d.]+)%\s+([\d.]+)%\s+(\d+)x(\d+)\s*\|\s*(.+)', ln.strip())
        if not m:
            raise BuildError(f'screenshot callout must look like "1. 25.7% 20.7% 420x44 | text", got: {ln.strip()}')
        n, x, y, w, h, text = m.groups()
        anns += f'<div class="ann frag a{n}" data-f="{n}" style="left:{x}%;top:{y}%;width:{w}px;height:{h}px"><b>{n}</b></div>'
        notes += f'<div class="frag" data-f="{n}" data-hl=".a{n}"><span class="num">{n}</span><span>{ctx.inline(text)}</span></div>'
    frame = (f'<div class="browser"><div class="bar"><i></i><i></i><i></i><span>{H.escape(o.get("url", ""))}</span></div>'
             f'<div class="shot"><img src="{o["src"]}" alt="{H.escape(o.get("alt", ""))}">{anns}</div></div>')
    if not notes:
        return f'<div class="shot-solo {classes(args)}">{frame}</div>'
    return f'<div class="shot-row"><div class="shot-main">{frame}</div><div class="ann-list">{notes}</div></div>'


def cron(args, body, ctx):
    """Cron expression broken into its five fields. Args: the expression. Body: what it means."""
    fields = args.split()
    if len(fields) != 5:
        raise BuildError('cron needs exactly five fields, e.g. ::: cron 0 0 * * *')
    labels = ['minute', 'hour', 'day of month', 'month', 'day of week']
    cells = ''.join(f'<div class="cron"><b>{H.escape(f)}</b><span>{l}</span></div>' for f, l in zip(fields, labels))
    return f'<div class="cron-row">{cells}<div class="cron-means">{ctx.inline(body.strip())}</div></div>'


COMPONENTS = {
    'cover': cover, 'cards': cards, 'steps': steps, 'row': row, 'col': col, 'box': box,
    'callout': callout, 'chips': chips, 'patterns': patterns, 'flow': flow,
    'dag-run': dag_run, 'code-graph': code_graph, 'screenshot': screenshot, 'cron': cron,
    'legend': legend, 'agenda': agenda,
}
