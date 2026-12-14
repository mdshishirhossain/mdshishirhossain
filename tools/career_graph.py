"""Career drawn as a git commit graph.

Imported by build_assets.py; uses its helpers through `h`.
"""
import math


def setup(helpers):
    global h
    h = helpers


def _svg(W, H, label, body, css=''):
    style = ('<style>'
             '.pulse{animation:p 2s ease-in-out infinite}@keyframes p{50%{opacity:.3}}'
             '.blink{animation:b 1s steps(1) infinite}@keyframes b{50%{opacity:0}}'
             '.ring{transform-box:fill-box;transform-origin:center;animation:r 2.2s ease-out infinite}'
             '@keyframes r{0%{transform:scale(1);opacity:.9}100%{transform:scale(2.6);opacity:0}}'
             '.flow{stroke-dasharray:4 12;animation:f 1.4s linear infinite}@keyframes f{to{stroke-dashoffset:-32}}'
             + css + h.REDUCED + '</style>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'role="img" aria-label="{label}">{style}{body}</svg>')


def _wrap(text, n):
    words, lines, cur = text.split(), [], ''
    for w in words:
        if len(cur) + len(w) + 1 > n and cur:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + ' ' + w).strip()
    lines.append(cur)
    return lines


def _tile(x, y, w, hgt, t, extra=''):
    return (f'<rect x="{x+0.5}" y="{y+0.5}" width="{w-1}" height="{hgt-1}" rx="26" fill="{t["surf"]}" '
            f'stroke="{t["line"]}" {extra}/>')


# ------------------------------------------------------------------ commit graph
def career(dark, title=True):
    t = h.theme(dark)
    D = h.DATA
    esc, MONO, SANS = h.esc, h.MONO, h.SANS
    cg = D['career_graph']
    W, H = (1280, 600) if title else (1280, 530)
    colors = dict(a1=t['a1'], a2=t['a2'], a3=t['a3'], rose='#fb7185' if dark else '#be123c')
    main = t['a1']
    ym = 350 if title else 296
    slots = 6.0
    X = lambda s: 90 + s * (1040 / slots)
    lane_y = {-1: ym - 130, 1: ym + 110, -2: ym - 200, 2: ym + 180}
    glow = '<filter id="gl" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="5"/></filter>' if dark else ''
    lines, nodes, labels = '', '', ''

    def node(x, y, c, big=False):
        return f'<circle cx="{x:.0f}" cy="{y}" r="{12 if big else 8}" fill="{t["bg"]}" stroke="{c}" stroke-width="4"/>'

    def lab(x, y, title, sub, c, above):
        a, b = (y - 50, y - 26) if above else (y + 36, y + 58)
        s = f'<text x="{x:.0f}" y="{a}" text-anchor="middle" font-family="{SANS}" font-size="17" font-weight="700" fill="{t["ink"]}">{esc(title)}</text>'
        if sub:
            s += f'<text x="{x:.0f}" y="{b}" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{c}">{esc(sub)}</text>'
        return s

    end = X(slots)
    path_main = f'M {X(0):.0f} {ym} L {end:.0f} {ym}'
    if glow:
        lines += f'<path d="{path_main}" stroke="{main}" stroke-width="10" opacity="0.35" filter="url(#gl)"/>'
    lines += f'<path d="{path_main}" stroke="{main}" stroke-width="4"/>'
    lines += f'<path class="flow" d="M {X(5):.0f} {ym} L {end:.0f} {ym}" stroke="{t["bg"]}" stroke-width="2"/>'
    nodes += node(X(0), ym, main)
    labels += lab(X(0), ym, cg['start']['title'], cg['start'].get('sub'), t['muted'], False)
    for b in cg['branches']:
        c = colors.get(b['color'], t['a2'])
        y = lane_y[b['lane']]
        x0, x1 = X(b['from']), X(b['to'])
        d = f'M {x0:.0f} {ym} C {x0+55:.0f} {ym}, {x0+35:.0f} {y}, {x0+90:.0f} {y} L {x1-90:.0f} {y} C {x1-35:.0f} {y}, {x1-55:.0f} {ym}, {x1:.0f} {ym}'
        if glow:
            lines += f'<path d="{d}" fill="none" stroke="{c}" stroke-width="10" opacity="0.35" filter="url(#gl)"/>'
        lines += f'<path d="{d}" fill="none" stroke="{c}" stroke-width="4"/>'
        up = b['lane'] < 0
        cs = b['commits']
        for i, cm in enumerate(cs):
            cx = x0 + 100 + (x1 - x0 - 200) * i / (len(cs) - 1) if len(cs) > 1 else (x0 + x1) / 2
            nodes += node(cx, y, c)
            sub = cm.get('sub') or (b['name'] if i == 0 else '')
            labels += lab(cx, y, cm['title'], sub, c, up if i % 2 == 0 else not up)
        mg = b['merge']
        if mg.get('tag'):
            nodes += f'<circle cx="{x1:.0f}" cy="{ym}" r="26" fill="{main}" fill-opacity="0.18"/>' + node(x1, ym, main, True)
            tw = len(mg['tag']) * 10 + 34
            nodes += (f'<rect x="{x1-tw/2:.0f}" y="{ym-64}" width="{tw}" height="28" rx="14" fill="{main}"/>'
                      f'<text x="{x1:.0f}" y="{ym-45}" text-anchor="middle" font-family="{MONO}" font-size="14" font-weight="700" fill="{t["bg"]}">{esc(mg["tag"])}</text>')
            labels += lab(x1, ym, mg['title'], mg.get('sub'), main, False)
        else:
            nodes += node(x1, ym, main)
            labels += lab(x1, ym, mg['title'], mg.get('sub'), t['muted'], not up)
    head = 'HEAD → next role' if D.get('availability') else 'HEAD'
    nodes += node(end, ym, t['ink'])
    hw = len(head) * 9 + 30
    nodes += (f'<rect x="{end-hw/2:.0f}" y="{ym-64}" width="{hw}" height="28" rx="14" fill="none" stroke="{t["ink"]}"/>'
              f'<text x="{end:.0f}" y="{ym-45}" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{t["ink"]}">{head}</text>')
    merged = len(cg['branches'])
    title_svg = (f'<text x="46" y="122" font-family="{SANS}" font-size="44" font-weight="800" '
                 f'letter-spacing="-1.5" fill="{t["ink"]}">Career, as a commit graph</text>') if title else ''
    body = f'''<defs>{glow}<radialGradient id="cgg" cx="0.85" cy="0.6" r="0.6"><stop offset="0" stop-color="{main}" stop-opacity="{t['glow']*0.3}"/><stop offset="1" stop-color="{main}" stop-opacity="0"/></radialGradient></defs>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="26" fill="{t['surf']}" stroke="{t['line']}"/>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="26" fill="url(#cgg)"/>
<text x="48" y="66" font-family="{MONO}" font-size="16" fill="{t['muted']}"><tspan fill="{main}">$</tspan> git log --graph --all</text>
{title_svg}
<text x="{W-48}" y="66" text-anchor="end" font-family="{MONO}" font-size="15" fill="{t['muted']}">⎇ main · {merged} branches merged</text>
{lines}{nodes}{labels}
<text x="48" y="{H-30}" font-family="{MONO}" font-size="13" fill="{t['faint']}">each branch is a real project · months shown only where recorded</text>'''
    label = 'Career as a commit graph: ' + '; '.join(
        f"{b['name']} merged as {b['merge']['title']} ({b['merge'].get('sub', '')})" for b in cg['branches'])
    return _svg(W, H, esc(label), body)
