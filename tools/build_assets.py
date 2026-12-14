"""Build the SVG images used by the profile README.

Edit tools/profile.json, then run:  python3 tools/build_assets.py
Needs Python 3 and Pillow (pip install pillow). If the Inter font is
installed, it is used to measure text; otherwise widths are estimated.
"""
import base64, io, json, os
from PIL import Image, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'assets') + os.sep
ICONS = json.load(open(os.path.join(HERE, 'icons.json')))
DATA = json.load(open(os.path.join(HERE, 'profile.json'), encoding='utf-8'))

SANS = "'Inter', ui-sans-serif, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, 'SF Mono', SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
RM = '@media (prefers-reduced-motion: reduce){*{animation:none!important}}'
CSS = ('.pulse{animation:p 2s ease-in-out infinite}@keyframes p{50%{opacity:.3}}'
       '.ring{transform-box:fill-box;transform-origin:center;animation:r 2.2s ease-out infinite}'
       '@keyframes r{0%{transform:scale(1);opacity:.9}100%{transform:scale(2.6);opacity:0}}'
       '.float{animation:fl 5s ease-in-out infinite}@keyframes fl{50%{transform:translateY(-8px)}}'
       '.beam{animation:bs 6s ease-in-out infinite}@keyframes bs{50%{opacity:.55}}'
       '.border{stroke-dasharray:90 910;animation:bd 7s linear infinite}@keyframes bd{to{stroke-dashoffset:-1000}}'
       '.flow{stroke-dasharray:4 12;animation:f 1.4s linear infinite}@keyframes f{to{stroke-dashoffset:-32}}')
W = 1280


# ---------------------------------------------------------------- helpers
def esc(s):
    return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


_FONT_DIR = '/usr/share/fonts/opentype/inter/'
_FONTS = {}


def tw(text, size, weight='Regular', mono=False, ls=0.0):
    """Width of a line of text in px."""
    if mono:
        return len(text) * size * 0.602 + ls * len(text)
    key = (weight, size)
    if key not in _FONTS:
        try:
            _FONTS[key] = ImageFont.truetype(_FONT_DIR + f'Inter-{weight}.otf', size)
        except OSError:
            _FONTS[key] = None
    f = _FONTS[key]
    w = f.getlength(text) if f else len(text) * size * 0.56
    return w * 1.04 + ls * len(text)  # 4% slack for fallback system fonts


def wrap(text, size, maxw, weight='Regular'):
    lines, cur = [], ''
    # split on plain spaces only, so a no-break space keeps words together
    for word in text.split(' '):
        trial = (cur + ' ' + word).strip()
        if cur and tw(trial, size, weight) > maxw:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    return lines + [cur] if cur else lines


def T(dark):
    if dark:
        return dict(dark=True, bg='#050506', surf='#0d0e11', ink='#fafafa', ink2='#a1a1aa', muted='#71717a',
                    line='#ffffff', lineop=0.10, glass='#ffffff', glassop=0.045, solid='#141518',
                    a1='#c5f25b', a2='#5eead4', a3='#a78bfa', rose='#fb7185', indigo='#818cf8', amber='#fbbf24',
                    beam=0.26, grid=0.07, shadow=0.5)
    return dict(dark=False, bg='#fbfbfa', surf='#ffffff', ink='#0a0a0a', ink2='#52525b', muted='#71717a',
                line='#000000', lineop=0.10, glass='#ffffff', glassop=0.8, solid='#ffffff',
                a1='#4d7c0f', a2='#0f766e', a3='#6d28d9', rose='#be123c', indigo='#4f46e5', amber='#b45309',
                beam=0.12, grid=0.06, shadow=0.10)


def svg(w, h, label, body, t, defs='', css=''):
    common = f'''<linearGradient id="gb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t['line']}" stop-opacity="{0.24 if t['dark'] else 0.13}"/><stop offset="1" stop-color="{t['line']}" stop-opacity="0.05"/></linearGradient>
<linearGradient id="hg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t['ink']}"/><stop offset="1" stop-color="{t['ink']}" stop-opacity="0.55"/></linearGradient>
<linearGradient id="hl" gradientUnits="userSpaceOnUse" x1="0" x2="{w}" y1="0" y2="0"><stop offset="0.15" stop-color="{t['line']}" stop-opacity="0"/><stop offset="0.5" stop-color="{t['line']}" stop-opacity="{0.35 if t['dark'] else 0.12}"/><stop offset="0.85" stop-color="{t['line']}" stop-opacity="0"/></linearGradient>
<filter id="sh" x="-20%" y="-40%" width="140%" height="200%"><feDropShadow dx="0" dy="10" stdDeviation="14" flood-color="#000" flood-opacity="{t['shadow']}"/></filter>'''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
            f'aria-label="{esc(label)}"><defs>{common}{defs}<style>{CSS}{css}{RM}</style></defs>{body}</svg>')


def frame(w, h, t, glow=None, gx=0.12, gy=0.0, gr=0.75, op=None):
    """Card background: fill, soft accent glow, hairline border, top highlight."""
    g = ''
    if glow:
        o = op if op is not None else (0.13 if t['dark'] else 0.06)
        g = (f'<radialGradient id="glow" cx="{gx}" cy="{gy}" r="{gr}"><stop offset="0" stop-color="{glow}" stop-opacity="{o}"/>'
             f'<stop offset="1" stop-color="{glow}" stop-opacity="0"/></radialGradient>')
    body = f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="28" fill="{t["bg"]}"/>'
    if glow:
        body += f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="28" fill="url(#glow)"/>'
    body += (f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="28" fill="none" stroke="{t["line"]}" stroke-opacity="{t["lineop"]}"/>'
             f'<line x1="0" y1="0.6" x2="{w}" y2="0.6" stroke="url(#hl)"/>')
    return g, body


def glass(x, y, w, h, r, t, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{t["glass"]}" fill-opacity="{t["glassop"]}" stroke="url(#gb)" {extra}/>'


def pill(x, y, text, col, t, h=30, size=13, dot=False, anchor='start'):
    """Tinted mono pill. Returns (svg, width)."""
    w = tw(text, size, mono=True, ls=1.2) + (46 if dot else 28)
    if anchor == 'end':
        x -= w
    s = (f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="{h/2}" fill="{col}" fill-opacity="0.13" '
         f'stroke="{col}" stroke-opacity="0.45"/>')
    tx = x + 14
    if dot:
        s += f'<circle class="pulse" cx="{x+18:.1f}" cy="{y+h/2}" r="4.5" fill="{col}"/>'
        tx = x + 32
    s += (f'<text x="{tx:.1f}" y="{y+h/2+size*0.36:.1f}" font-family="{MONO}" font-size="{size}" font-weight="700" '
          f'letter-spacing="1.2" fill="{col}">{esc(text)}</text>')
    return s, w


def head(t, kicker, title, note, col):
    """Section header: kicker pill, title, right-aligned note."""
    p, pw = pill(64, 50, kicker, col, t)
    tx = 64 + pw + 18
    s = p + (f'<text x="{tx:.0f}" y="78" font-family="{SANS}" font-size="38" font-weight="700" letter-spacing="-1.4" '
             f'fill="{t["ink"]}">{esc(title)}</text>')
    if note:
        assert tx + tw(title, 38, 'Bold') + 40 < W - 64 - tw(note, 16), (title, note)
        s += f'<text x="{W-64}" y="72" text-anchor="end" font-family="{SANS}" font-size="16" fill="{t["muted"]}">{esc(note)}</text>'
    return s


def chips(x, y, items, t, size=15, h=32, maxx=None, gap=8):
    s, cx, cy = '', x, y
    for it in items:
        w = tw(it, size, mono=True) + 26
        if maxx and cx + w > maxx:
            cx, cy = x, cy + h + gap
        s += glass(cx, cy, w, h, h / 2, t)
        s += f'<text x="{cx+13:.1f}" y="{cy+h/2+size*0.36:.1f}" font-family="{MONO}" font-size="{size}" fill="{t["ink2"]}">{esc(it)}</text>'
        cx += w + gap
    return s


def webp_b64(path, size, q=76):
    im = Image.open(path).convert('RGB').resize(size, Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, 'WEBP', quality=q)
    return base64.b64encode(b.getvalue()).decode()


def icon(key, x, y, size, color=None):
    ic = ICONS[key]
    return (f'<path transform="translate({x:.1f} {y:.1f}) scale({size/24:.4f})" fill="{color or "#" + ic["hex"]}" '
            f'd="{ic["path"]}"/>')


def browser(x, y, w, t, url, img_b64, cid):
    """Browser window with a 16:10 screenshot. Returns (svg, height)."""
    ih = w * 0.625
    h = 40 + ih
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h:.0f}" rx="16" fill="{"#0e0f12" if t["dark"] else "#ffffff"}" stroke="url(#gb)"/>'
         f'<circle cx="{x+22}" cy="{y+20}" r="6" fill="#ff5f57"/><circle cx="{x+42}" cy="{y+20}" r="6" fill="#febc2e"/>'
         f'<circle cx="{x+62}" cy="{y+20}" r="6" fill="#28c840"/>'
         f'<rect x="{x+w/2-150:.0f}" y="{y+9}" width="300" height="23" rx="11.5" fill="{t["line"]}" fill-opacity="0.06"/>'
         f'<text x="{x+w/2:.0f}" y="{y+25}" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{t["ink2"]}">{esc(url)}</text>'
         f'<clipPath id="{cid}"><path d="M{x} {y+40} H{x+w} V{y+h-16} Q{x+w} {y+h} {x+w-16} {y+h} H{x+16} Q{x} {y+h} {x} {y+h-16} Z"/></clipPath>'
         f'<image clip-path="url(#{cid})" x="{x}" y="{y+40}" width="{w}" height="{ih:.0f}" preserveAspectRatio="xMidYMin slice" '
         f'href="data:image/webp;base64,{img_b64}"/>')
    return s, h


# ---------------------------------------------------------------- hero
def hero(dark):
    t = T(dark)
    H, cx = 760, W / 2
    shot = webp_b64(os.path.join(HERE, 'images', 'npiub-home.webp'), (1056, 660), q=74)
    hz = 452
    grid = ''.join(f'<line x1="{cx + i*14:.0f}" y1="{hz}" x2="{cx + i*130:.0f}" y2="{H}"/>' for i in range(-14, 15))
    yy, step = hz + 6, 6
    while yy < H:
        grid += f'<line x1="0" y1="{yy:.0f}" x2="{W}" y2="{yy:.0f}"/>'
        step *= 1.35
        yy += step
    mx, my, mw = 200, 470, 880
    shot_svg, mh = browser(mx, my, mw, t, 'npiub.edu.bd', shot, 'shot')
    chips_svg = ''
    pos = [(92, 600, 0), (968, 540, 1.6), (1000, 650, 0.8)]
    for (x, y, dl), c in zip(pos, DATA['hero_chips']):
        w = tw(c['text'], 16, mono=True) + 66
        if x + w > W - 24:
            x = W - 24 - w
        chips_svg += (f'<g class="float" style="animation-delay:{dl}s"><rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="46" rx="23" '
                      f'fill="{t["solid"]}" stroke="url(#gb)" filter="url(#sh)"/>'
                      f'<text x="{x+22:.0f}" y="{y+29}" font-family="{SANS}" font-size="15" fill="{t[c["color"]]}">{esc(c["icon"])}</text>'
                      f'<text x="{x+44:.0f}" y="{y+29}" font-family="{MONO}" font-size="16" fill="{t["ink"]}">{esc(c["text"])}</text></g>')
    a = DATA['announcement']
    tag_w = tw(a['tag'], 13, mono=True, ls=1.2) + 28
    ann_w = tag_w + tw(a['text'] + '  →', 16) + 34
    ax = cx - ann_w / 2
    btn2 = DATA['availability_short']
    defs = f'''<linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t['line']}" stop-opacity="{t['beam']}"/><stop offset="1" stop-color="{t['line']}" stop-opacity="0"/></linearGradient>
<radialGradient id="haze" cx="0.5" cy="0.6" r="0.5"><stop offset="0" stop-color="{t['a3']}" stop-opacity="{0.45 if dark else 0.18}"/><stop offset="0.5" stop-color="{t['a1']}" stop-opacity="{0.12 if dark else 0.06}"/><stop offset="1" stop-color="{t['a1']}" stop-opacity="0"/></radialGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0.5" stop-color="{t['bg']}" stop-opacity="0"/><stop offset="1" stop-color="{t['bg']}"/></linearGradient>
<linearGradient id="gfade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t['bg']}"/><stop offset="0.4" stop-color="{t['bg']}" stop-opacity="0"/></linearGradient>
<linearGradient id="bb" x1="0" x2="1"><stop offset="0" stop-color="{t['a1']}" stop-opacity="0"/><stop offset="0.5" stop-color="{t['a1']}"/><stop offset="1" stop-color="{t['a2']}" stop-opacity="0"/></linearGradient>
<filter id="blur40"><feGaussianBlur stdDeviation="40"/></filter>
<clipPath id="card"><rect width="{W}" height="{H}" rx="28"/></clipPath>'''
    body = f'''<g clip-path="url(#card)">
<rect width="{W}" height="{H}" fill="{t['bg']}"/>
<g stroke="{t['line']}" stroke-opacity="{t['grid']}">{grid}</g><rect y="{hz}" width="{W}" height="{H-hz}" fill="url(#gfade)"/>
<polygon class="beam" points="{cx-90},0 {cx+90},0 {cx+420},{H*0.75} {cx-420},{H*0.75}" fill="url(#beam)" filter="url(#blur40)"/>
<ellipse cx="{cx}" cy="{my+80}" rx="560" ry="200" fill="url(#haze)"/>
<g filter="url(#sh)">{shot_svg}</g>
<rect class="border" pathLength="1000" x="{mx}" y="{my}" width="{mw}" height="{mh:.0f}" rx="16" fill="none" stroke="url(#bb)" stroke-width="2"/>
<rect x="0" y="{my}" width="{W}" height="{H-my}" fill="url(#fade)"/>
</g>
{chips_svg}
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="28" fill="none" stroke="{t['line']}" stroke-opacity="{t['lineop']}"/>
<line x1="0" y1="0.6" x2="{W}" y2="0.6" stroke="url(#hl)"/>
{glass(ax, 54, ann_w, 40, 20, t)}
<rect x="{ax+6:.1f}" y="60" width="{tag_w:.1f}" height="28" rx="14" fill="{t['a1']}" fill-opacity="0.16"/>
<text x="{ax+6+tag_w/2:.1f}" y="79" text-anchor="middle" font-family="{MONO}" font-size="13" font-weight="700" letter-spacing="1.2" fill="{t['a1']}">{esc(a['tag'])}</text>
<text x="{ax+tag_w+20:.1f}" y="80" font-family="{SANS}" font-size="16" fill="{t['ink']}">{esc(a['text'])}  →</text>
<text x="{cx}" y="206" text-anchor="middle" font-family="{SANS}" font-size="96" font-weight="700" letter-spacing="-4.5" fill="url(#hg)">{esc(DATA['name'])}</text>
<text x="{cx}" y="262" text-anchor="middle" font-family="{SANS}" font-size="24" fill="{t['ink2']}">{esc(DATA['pitch'])}</text>
<text x="{cx}" y="302" text-anchor="middle" font-family="{MONO}" font-size="15" letter-spacing="1.5" fill="{t['muted']}">{esc(DATA['stack_line'])}</text>
<rect x="{cx-196}" y="336" width="190" height="52" rx="26" fill="{t['ink']}"/>
<text x="{cx-101}" y="368" text-anchor="middle" font-family="{SANS}" font-size="17" font-weight="600" fill="{t['bg']}">See the work  →</text>
{glass(cx+6, 336, 190, 52, 26, t)}
<circle class="pulse" cx="{cx+34}" cy="362" r="5" fill="{t['a1']}"/>
<text x="{cx+108}" y="368" text-anchor="middle" font-family="{SANS}" font-size="17" font-weight="600" fill="{t['ink']}">{esc(btn2)}</text>'''
    label = (f"{DATA['name']} — {DATA['headline']}. {DATA['pitch']} Now live: npiub.edu.bd, "
             + '; '.join(c['text'] for c in DATA['hero_chips']) + '.')
    return svg(W, H, label, body, t, defs)


# ---------------------------------------------------------------- specs
def specs(dark):
    t = T(dark)
    items = DATA['specs']
    n, gap, top, th = len(items), 16, 124, 200
    tw_ = (W - 128 - gap * (n - 1)) / n
    cols = ['a1', 'a2', 'a3', 'indigo']
    body = ''
    for i, m in enumerate(items):
        x = 64 + i * (tw_ + gap)
        c = t[cols[i % 4]]
        body += glass(x, top, tw_, th, 20, t)
        body += f'<rect x="{x+26:.0f}" y="{top+26}" width="22" height="3" rx="1.5" fill="{c}"/>'
        body += (f'<text x="{x+24:.0f}" y="{top+102}" font-family="{SANS}" font-size="56" font-weight="700" letter-spacing="-2.5" '
                 f'fill="url(#hg)">{esc(m["value"])}</text>')
        body += f'<text x="{x+26:.0f}" y="{top+140}" font-family="{SANS}" font-size="18" fill="{t["ink"]}">{esc(m["label"])}</text>'
        body += f'<text x="{x+26:.0f}" y="{top+172}" font-family="{MONO}" font-size="12" fill="{t["muted"]}">↳ {esc(m["source"])}</text>'
        assert tw(m['source'], 12, mono=True) + 52 < tw_, m
    H = top + th + 52
    g, f = frame(W, H, t, t['a2'], 0.9, 0)
    label = 'Specs: ' + '; '.join(f"{m['value']} {m['label']} ({m['source']})" for m in items) + '.'
    return svg(W, H, label, f + head(t, 'SPECS', 'By the numbers', 'Every figure has a source.', t['a2']) + body, t, g)


# ---------------------------------------------------------------- products
def product_npiub(dark):
    t = T(dark)
    p = DATA['products']['npiub']
    H = 800
    acc = t['indigo']
    home = webp_b64(os.path.join(HERE, 'images', 'npiub-home.webp'), (1240, 775), q=74)
    mob = webp_b64(os.path.join(HERE, 'images', 'npiub-mobile.webp'), (300, 650), q=74)
    px, py, pw, ph = 40, 124, W - 80, 636
    body = head(t, 'PRODUCTS', 'Shipped work', 'Select a card to read its case study.', acc)
    body += glass(px, py, pw, ph, 22, t)
    lx = 84
    body += f'<text x="{lx}" y="{py+56}" font-family="{MONO}" font-size="13" font-weight="700" letter-spacing="2" fill="{acc}">{esc(p["kicker"])}</text>'
    st, _ = pill(lx, py + 74, p['status'], t['a1'], t, h=32, dot=True)
    body += st
    y = py + 166
    for ln in p['name']:
        body += f'<text x="{lx-2}" y="{y}" font-family="{SANS}" font-size="46" font-weight="700" letter-spacing="-1.8" fill="{t["ink"]}">{esc(ln)}</text>'
        y += 54
    y += 2
    for ln in wrap(p['summary'], 19, 410):
        body += f'<text x="{lx}" y="{y}" font-family="{SANS}" font-size="19" fill="{t["ink2"]}">{esc(ln)}</text>'
        y += 28
    y += 18
    for ft in p['features']:
        body += (f'<circle cx="{lx+9}" cy="{y-6}" r="9" fill="{t["a1"]}" fill-opacity="0.15"/>'
                 f'<path d="M{lx+5} {y-6} l3 3 l5 -6" fill="none" stroke="{t["a1"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<text x="{lx+28}" y="{y}" font-family="{SANS}" font-size="17" fill="{t["ink"]}">{esc(ft)}</text>')
        y += 32
    body += chips(lx, y + 6, p['tech'], t, size=14, h=30, maxx=500)
    body += f'<text x="{lx}" y="{py+ph-30}" font-family="{MONO}" font-size="15" fill="{t["muted"]}">Read the case study  →</text>'
    bx, by, bw = 540, py + 56, 620
    bsvg, bh = browser(bx, by, bw, t, 'npiub.edu.bd', home, 'shot')
    body += f'<g filter="url(#sh)">{bsvg}</g>'
    body += f'<rect class="border" pathLength="1000" x="{bx}" y="{by}" width="{bw}" height="{bh:.0f}" rx="16" fill="none" stroke="url(#bb)" stroke-width="2"/>'
    fx, fy = 1060, 370
    body += (f'<g filter="url(#sh)"><rect x="{fx-8}" y="{fy-8}" width="156" height="316" rx="28" fill="{"#18181b" if dark else "#e4e4e7"}" stroke="url(#gb)"/>'
             f'<clipPath id="ph"><rect x="{fx}" y="{fy}" width="140" height="300" rx="21"/></clipPath>'
             f'<image clip-path="url(#ph)" x="{fx}" y="{fy}" width="140" height="303" preserveAspectRatio="xMidYMin slice" href="data:image/webp;base64,{mob}"/>'
             f'<rect x="{fx+48}" y="{fy+6}" width="44" height="11" rx="5.5" fill="#0a0a0a"/></g>')
    assert y + 6 + 2 * 38 < py + ph - 50, y
    g, f = frame(W, H, t, acc, 0.85, 0.1)
    defs = g + (f'<linearGradient id="bb" x1="0" x2="1"><stop offset="0" stop-color="{acc}" stop-opacity="0"/>'
                f'<stop offset="0.5" stop-color="{acc}"/><stop offset="1" stop-color="{t["a1"]}" stop-opacity="0"/></linearGradient>')
    label = f"Products. Flagship: NPI University website — {p['status']}. {p['summary']} " + '; '.join(p['features']) + '.'
    return svg(W, H, label, f + body, t, defs)


def _small_card(t, p, acc, visual, H=800, Wc=640):
    body = f'<text x="44" y="66" font-family="{MONO}" font-size="14" font-weight="700" letter-spacing="2" fill="{acc}">{esc(p["kicker"])}</text>'
    body += f'<text x="42" y="128" font-family="{SANS}" font-size="50" font-weight="700" letter-spacing="-2" fill="{t["ink"]}">{esc(p["name"])}</text>'
    lines = wrap(p['summary'], 21, Wc - 88)
    assert len(lines) <= 2, lines
    for i, ln in enumerate(lines):
        body += f'<text x="44" y="{172+i*31}" font-family="{SANS}" font-size="21" fill="{t["ink2"]}">{esc(ln)}</text>'
    body += visual
    body += f'<text x="{Wc-44}" y="612" text-anchor="end" font-family="{MONO}" font-size="12" fill="{t["muted"]}">Illustration, not live data</text>'
    st, _ = pill(44, 640, p['status'], acc, t, h=34, size=14, dot=True)
    body += st
    body += chips(44, 694, p['tech'], t, size=14, h=32, maxx=Wc - 44)
    body += f'<text x="{Wc-44}" y="764" text-anchor="end" font-family="{MONO}" font-size="15" fill="{t["muted"]}">Read the case study  →</text>'
    return body


def product_unibus(dark):
    t = T(dark)
    p = DATA['products']['unibus']
    Wc, H = 640, 800
    acc = t['a2']
    route = 'M 84 560 L 84 500 L 150 434 L 286 434 L 350 370 L 350 316 L 420 262 L 556 262'
    streets = ''.join(f'<path d="M24 {y} H{Wc-24}"/>' for y in (300, 400, 520)) + \
              ''.join(f'<path d="M{x} 236 V590"/>' for x in (130, 250, 470))
    stops = ''
    for x, y, n, anc, lx, ly in [(84, 560, 'Campus', 'start', 104, 566), (218, 434, '', '', 0, 0),
                                 (350, 340, '', '', 0, 0), (556, 262, 'City', 'end', 556, 240)]:
        stops += f'<circle cx="{x}" cy="{y}" r="10" fill="{t["bg"]}" stroke="{acc}" stroke-width="4"/>'
        if n:
            stops += f'<text x="{lx}" y="{ly}" text-anchor="{anc}" font-family="{MONO}" font-size="15" fill="{t["ink2"]}">{n}</text>'
    visual = f'''<g fill="none" stroke="{t['line']}" stroke-opacity="0.05" stroke-width="12">{streets}</g>
<path d="{route}" fill="none" stroke="{t['line']}" stroke-opacity="0.07" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>
<path d="{route}" fill="none" stroke="{acc}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
<path class="flow" d="{route}" fill="none" stroke="{t['bg']}" stroke-width="2"/>
{stops}
<g><circle r="24" fill="{acc}" fill-opacity="0.18"/><circle r="14" fill="{acc}"/>
<path d="M-7 -6 h14 a2 2 0 0 1 2 2 v9 h-18 v-9 a2 2 0 0 1 2 -2z M-6 -3 h12 v4 h-12z" fill="{t['bg']}"/>
<animateMotion dur="8s" repeatCount="indefinite" path="{route}"/></g>
<g filter="url(#sh)" transform="translate(318 448)">
  <rect width="278" height="134" rx="18" fill="{t['solid']}" stroke="url(#gb)"/>
  <text x="20" y="32" font-family="{MONO}" font-size="12" font-weight="700" letter-spacing="2" fill="{t['muted']}">NEXT STOP · ETA</text>
  <text x="20" y="76" font-family="{SANS}" font-size="38" font-weight="700" letter-spacing="-1" fill="{t['ink']}">~4 min</text>
  <text x="20" y="104" font-family="{MONO}" font-size="14" fill="{acc}">confidence: high</text>
  <text x="20" y="122" font-family="{MONO}" font-size="12" fill="{t['muted']}">source: GPS device · 6 s ago</text>
</g>'''
    g, f = frame(Wc, H, t, acc, 0.9, 0, 0.9, 0.16 if dark else 0.07)
    label = f"UniBus Live — {p['summary']} Status: {p['status']}. Stack: {', '.join(p['tech'])}."
    return svg(Wc, H, label, f + _small_card(t, p, acc, visual), t, g)


def product_nirapod(dark):
    t = T(dark)
    p = DATA['products']['nirapod']
    Wc, H = 640, 800
    acc = t['rose']
    css = ('.on{animation:on 6s steps(1) infinite}.off{animation:off 6s steps(1) infinite}'
           '@keyframes on{0%,49%{opacity:0}50%,100%{opacity:1}}@keyframes off{0%,49%{opacity:1}50%,100%{opacity:0}}'
           '.bar{animation:bar 6s ease-in-out infinite}@keyframes bar{0%{width:140px}50%,100%{width:226px}}')
    rows = [('Consent recorded', 1), ('Background', 1), ('Access', 1), ('Experiences', 0)]
    rv = ''
    for i, (n, ok) in enumerate(rows):
        y = 150 + i * 50
        rv += f'<rect x="18" y="{y}" width="264" height="42" rx="11" fill="{t["line"]}" fill-opacity="0.04" stroke="url(#gb)"/>'
        rv += f'<text x="34" y="{y+27}" font-family="{SANS}" font-size="16" fill="{t["ink"]}">{n}</text>'
        if ok:
            rv += f'<text x="266" y="{y+27}" text-anchor="end" font-family="{MONO}" font-size="14" fill="{acc}">✓</text>'
        else:
            rv += f'<text class="off" x="266" y="{y+27}" text-anchor="end" font-family="{MONO}" font-size="13" fill="{t["amber"]}">● offline</text>'
            rv += f'<text class="on" x="266" y="{y+27}" text-anchor="end" font-family="{MONO}" font-size="13" fill="{acc}">✓ synced</text>'
    visual = f'''<g class="float"><g transform="translate(44 232)" filter="url(#sh)">
  <rect width="300" height="358" rx="34" fill="{t['solid']}" stroke="url(#gb)"/>
  <text x="20" y="42" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{t['muted']}">SECTION 4 / 4</text>
  <text class="off" x="280" y="42" text-anchor="end" font-family="{MONO}" font-size="12" fill="{t['amber']}">no signal</text>
  <text class="on" x="280" y="42" text-anchor="end" font-family="{MONO}" font-size="12" fill="{acc}">online</text>
  <rect x="20" y="56" width="260" height="7" rx="3.5" fill="{t['line']}" fill-opacity="0.1"/>
  <rect class="bar" x="20" y="56" width="226" height="7" rx="3.5" fill="{acc}"/>
  <text x="20" y="100" font-family="{SANS}" font-size="19" font-weight="700" fill="{t['ink']}">Progress is saved</text>
  <text x="20" y="126" font-family="{SANS}" font-size="19" font-weight="700" fill="{t['ink']}">on the device.</text>
  {rv}
</g></g>
<g transform="translate(392 262)" font-family="{MONO}">
  <text font-size="12" font-weight="700" letter-spacing="2" fill="{t['muted']}">EXPORT</text>
  <text y="36" font-size="16" fill="{t['ink']}">q12_a <tspan fill="{acc}">0/1</tspan></text>
  <text y="64" font-size="16" fill="{t['ink']}">q12_b <tspan fill="{acc}">0/1</tspan></text>
  <text y="92" font-size="16" fill="{t['ink']}">q13   <tspan fill="{acc}">1–5</tspan></text>
  <line x1="0" y1="114" x2="200" y2="114" stroke="{t['line']}" stroke-opacity="0.12"/>
  <text y="144" font-size="16" fill="{t['muted']}" text-decoration="line-through">name</text>
  <text y="172" font-size="16" fill="{t['muted']}" text-decoration="line-through">phone</text>
  <text y="204" font-size="14" fill="{acc}">never exported</text>
  <text y="262" font-size="12" font-weight="700" letter-spacing="2" fill="{t['muted']}">CONSENT</text>
  <text y="290" font-size="16" fill="{t['ink']}">checked first</text>
</g>'''
    g, f = frame(Wc, H, t, acc, 0.9, 0, 0.9, 0.16 if dark else 0.07)
    label = f"Nirapod — {p['summary']} Status: {p['status']}. Stack: {', '.join(p['tech'])}."
    return svg(Wc, H, label, f + _small_card(t, p, acc, visual), t, g, css)


# ---------------------------------------------------------------- release notes
def releases(dark):
    t = T(dark)
    y, body = 140, ''
    for i, r in enumerate(DATA['releases']):
        col = t[r['color']]
        h = 86 + len(r['notes']) * 30
        body += f'<circle cx="236" cy="{y+34}" r="7" fill="{t["bg"]}" stroke="{col}" stroke-width="3"/>'
        if i == 0:
            body += f'<circle class="ring" cx="236" cy="{y+34}" r="9" fill="none" stroke="{col}" stroke-width="2"/>'
        body += f'<text x="64" y="{y+30}" font-family="{MONO}" font-size="22" font-weight="700" fill="{t["ink"]}">{esc(r["version"])}</text>'
        body += f'<text x="64" y="{y+56}" font-family="{MONO}" font-size="13" letter-spacing="1.5" fill="{t["muted"]}">{esc(r["date"])}</text>'
        body += glass(270, y, W - 64 - 270, h, 20, t)
        body += (f'<text x="300" y="{y+44}" font-family="{SANS}" font-size="26" font-weight="700" letter-spacing="-0.6" '
                 f'fill="{t["ink"]}">{esc(r["title"])}</text>')
        b, _ = pill(W - 64 - 28, y + 22, r['badge'], col, t, h=28, anchor='end')
        body += b
        for j, nt in enumerate(r['notes']):
            body += (f'<text x="300" y="{y+84+j*30}" font-family="{SANS}" font-size="18" fill="{t["ink2"]}">'
                     f'<tspan fill="{col}">+  </tspan>{esc(nt)}</text>')
        y += h + 20
    nx = DATA['next']
    body += f'<circle cx="236" cy="{y+31}" r="7" fill="none" stroke="{t["muted"]}" stroke-width="2" stroke-dasharray="3 3"/>'
    body += f'<text x="64" y="{y+38}" font-family="{MONO}" font-size="22" font-weight="700" fill="{t["muted"]}">next</text>'
    body += (f'<rect x="270" y="{y}" width="{W-64-270}" height="62" rx="20" fill="none" stroke="{t["line"]}" '
             f'stroke-opacity="0.25" stroke-dasharray="6 6"/>')
    body += (f'<text x="300" y="{y+38}" font-family="{SANS}" font-size="20" fill="{t["ink2"]}">{esc(nx["lead"])} '
             f'<tspan fill="{t["ink"]}" font-weight="600">{esc(nx["text"])}</tspan></text>')
    line = f'<line x1="236" y1="160" x2="236" y2="{y+24}" stroke="url(#vl)" stroke-width="2"/>'
    H = y + 62 + 52
    g, f = frame(W, H, t, t['a1'], 0.1, 0)
    g += (f'<linearGradient id="vl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t["a1"]}"/>'
          f'<stop offset="0.6" stop-color="{t["a3"]}"/><stop offset="1" stop-color="{t["muted"]}" stop-opacity="0.3"/></linearGradient>')
    label = 'Release notes. ' + ' '.join(f"{r['version']}, {r['date'].title()}: {r['title']} ({r['badge'].lower()})." for r in DATA['releases']) + \
            f" Next: {nx['text']}"
    return svg(W, H, label, f + head(t, 'CHANGELOG', 'Release notes', 'Version numbers are a story device, not a claim.', t['a1']) + line + body, t, g)


# ---------------------------------------------------------------- integrations
def integrations(dark):
    t = T(dark)
    dark_icons = {'siNextdotjs', 'siExpress', 'siVercel', 'siSocketdotio', 'siPrisma', 'siGithub', 'siPayloadcms'}
    if dark:
        dark_icons |= {'siMysql'}  # brand colour too dark on a dark card
    x0, xmax, ch, gap = 312, W - 64, 48, 10
    cols = ['a1', 'a2', 'a3', 'indigo']
    y, body = 136, ''
    for gi, grp in enumerate(DATA['stack']):
        col = t[cols[gi % 4]]
        x, ry = x0, y
        for k, name in grp['items']:
            w = tw(name, 16, 'SemiBold') + 64
            if x + w > xmax:
                x, ry = x0, ry + ch + gap
            body += glass(x, ry, w, ch, 14, t)
            if k:
                body += icon(k, x + 16, ry + 13, 22, t['ink'] if k in dark_icons else None)
            else:
                body += (f'<rect x="{x+17:.1f}" y="{ry+14}" width="20" height="20" rx="6" fill="none" stroke="{t["a2"]}" stroke-width="2"/>'
                         f'<path d="M{x+22:.1f} {ry+24} l3 3 l6 -7" fill="none" stroke="{t["a2"]}" stroke-width="2"/>')
            body += f'<text x="{x+48:.1f}" y="{ry+30}" font-family="{SANS}" font-size="16" font-weight="600" fill="{t["ink"]}">{esc(name)}</text>'
            x += w + gap
        body += f'<rect x="64" y="{y+6}" width="3" height="16" rx="1.5" fill="{col}"/>'
        body += f'<text x="78" y="{y+20}" font-family="{MONO}" font-size="13" font-weight="700" letter-spacing="2" fill="{col}">{esc(grp["group"])}</text>'
        for j, ln in enumerate(wrap(grp['evidence'].replace(' · ', '\u00a0· '), 14, 236)):
            body += f'<text x="64" y="{y+46+j*22}" font-family="{SANS}" font-size="14" fill="{t["muted"]}">{esc(ln)}</text>'
        y = ry + ch + 22
        if gi < len(DATA['stack']) - 1:
            body += f'<line x1="64" y1="{y}" x2="{W-64}" y2="{y}" stroke="{t["line"]}" stroke-opacity="0.07"/>'
        y += 22
    H = y + 30
    g, f = frame(W, H, t, t['a3'], 0.9, 0)
    label = 'Integrations, ordered by evidence. ' + ' '.join(
        f"{g_['group'].title()} ({g_['evidence']}): " + ', '.join(n for _, n in g_['items']) + '.' for g_ in DATA['stack'])
    return svg(W, H, label, f + head(t, 'INTEGRATIONS', 'Works with', 'Rows are ordered by the strength of the evidence.', t['a3']) + body, t, g)


# ---------------------------------------------------------------- checklist
def checklist(dark):
    t = T(dark)
    items = DATA['checklist']
    gap, top, chh = 20, 124, 172
    cw = (W - 128 - gap) / 2
    body = ''
    for i, c in enumerate(items):
        x = 64 + (i % 2) * (cw + gap)
        y = top + (i // 2) * (chh + gap)
        body += glass(x, y, cw, chh, 20, t)
        body += (f'<circle cx="{x+40:.0f}" cy="{y+44}" r="15" fill="{t["a1"]}" fill-opacity="0.15" stroke="{t["a1"]}" stroke-opacity="0.5"/>'
                 f'<path d="M{x+33:.0f} {y+44} l5 5 l9 -10" fill="none" stroke="{t["a1"]}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>')
        body += f'<text x="{x+72:.0f}" y="{y+52}" font-family="{SANS}" font-size="23" font-weight="700" letter-spacing="-0.4" fill="{t["ink"]}">{esc(c["title"])}</text>'
        body += f'<text x="{x+cw-28:.0f}" y="{y+50}" text-anchor="end" font-family="{MONO}" font-size="13" fill="{t["muted"]}">{i+1:02d}</text>'
        lines = wrap(c['text'], 18, cw - 100)
        assert len(lines) <= 3, lines
        for j, ln in enumerate(lines):
            body += f'<text x="{x+72:.0f}" y="{y+94+j*28}" font-family="{SANS}" font-size="18" fill="{t["ink2"]}">{esc(ln)}</text>'
    rows = (len(items) + 1) // 2
    H = top + rows * chh + (rows - 1) * gap + 52
    g, f = frame(W, H, t, t['a1'], 0.5, 0, 0.8)
    label = 'Release checklist: ' + ' '.join(f"{c['title']}. {c['text']}" for c in items)
    return svg(W, H, label, f + head(t, 'QUALITY BAR', 'Release checklist', 'Done before anything ships.', t['a1']) + body, t, g)


# ---------------------------------------------------------------- call to action
def cta(dark):
    t = T(dark)
    H, cx = 470, W / 2
    hz = 330
    grid = ''.join(f'<line x1="{cx + i*14:.0f}" y1="{hz}" x2="{cx + i*130:.0f}" y2="{H}"/>' for i in range(-14, 15))
    yy, step = hz + 6, 6
    while yy < H:
        grid += f'<line x1="0" y1="{yy:.0f}" x2="{W}" y2="{yy:.0f}"/>'
        step *= 1.35
        yy += step
    av = DATA['availability']
    aw = tw(av, 15, mono=True) + 50
    url = DATA['portfolio'] + '  →'
    bw = tw(url, 17, 'SemiBold') + 56
    defs = f'''<linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t['line']}" stop-opacity="{t['beam']}"/><stop offset="1" stop-color="{t['line']}" stop-opacity="0"/></linearGradient>
<linearGradient id="gfade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t['bg']}"/><stop offset="0.6" stop-color="{t['bg']}" stop-opacity="0"/></linearGradient>
<linearGradient id="ag" gradientUnits="userSpaceOnUse" x1="{cx-300}" x2="{cx+300}" y1="0" y2="0"><stop offset="0" stop-color="{t['a1']}"/><stop offset="0.5" stop-color="{t['a2']}"/><stop offset="1" stop-color="{t['a3']}"/></linearGradient>
<radialGradient id="haze" cx="0.5" cy="1" r="0.6"><stop offset="0" stop-color="{t['a3']}" stop-opacity="{0.3 if dark else 0.12}"/><stop offset="1" stop-color="{t['a3']}" stop-opacity="0"/></radialGradient>
<filter id="blur40"><feGaussianBlur stdDeviation="40"/></filter>
<clipPath id="card"><rect width="{W}" height="{H}" rx="28"/></clipPath>'''
    l1, l2 = DATA['cta']
    body = f'''<g clip-path="url(#card)"><rect width="{W}" height="{H}" fill="{t['bg']}"/>
<g stroke="{t['line']}" stroke-opacity="{t['grid']}">{grid}</g><rect y="{hz}" width="{W}" height="{H-hz}" fill="url(#gfade)"/>
<rect width="{W}" height="{H}" fill="url(#haze)"/>
<polygon class="beam" points="{cx-80},0 {cx+80},0 {cx+360},{H*0.8} {cx-360},{H*0.8}" fill="url(#beam)" filter="url(#blur40)"/></g>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="28" fill="none" stroke="{t['line']}" stroke-opacity="{t['lineop']}"/>
<line x1="0" y1="0.6" x2="{W}" y2="0.6" stroke="url(#hl)"/>
{glass(cx-aw/2, 58, aw, 38, 19, t)}
<circle class="pulse" cx="{cx-aw/2+22:.1f}" cy="77" r="5" fill="{t['a1']}"/>
<text x="{cx-aw/2+36:.1f}" y="82" font-family="{MONO}" font-size="15" fill="{t['ink']}">{esc(av)}</text>
<text x="{cx}" y="182" text-anchor="middle" font-family="{SANS}" font-size="64" font-weight="700" letter-spacing="-2.6" fill="url(#hg)">{esc(l1)}</text>
<text x="{cx}" y="254" text-anchor="middle" font-family="{SANS}" font-size="64" font-weight="700" letter-spacing="-2.6" fill="url(#ag)">{esc(l2)}</text>
<rect x="{cx-bw/2:.1f}" y="300" width="{bw:.1f}" height="54" rx="27" fill="{t['ink']}"/>
<text x="{cx}" y="333" text-anchor="middle" font-family="{SANS}" font-size="17" font-weight="600" fill="{t['bg']}">{esc(url)}</text>'''
    return svg(W, H, f"{l1} {l2} {av}. {DATA['portfolio']}", body, t, defs)


# ---------------------------------------------------------------- output
files = {}
for dark, sfx in ((True, 'dark'), (False, 'light')):
    files[f'hero-{sfx}.svg'] = hero(dark)
    files[f'specs-{sfx}.svg'] = specs(dark)
    files[f'product-npiub-{sfx}.svg'] = product_npiub(dark)
    files[f'product-unibus-{sfx}.svg'] = product_unibus(dark)
    files[f'product-nirapod-{sfx}.svg'] = product_nirapod(dark)
    files[f'releases-{sfx}.svg'] = releases(dark)
    files[f'integrations-{sfx}.svg'] = integrations(dark)
    files[f'checklist-{sfx}.svg'] = checklist(dark)
    files[f'cta-{sfx}.svg'] = cta(dark)
os.makedirs(OUT, exist_ok=True)
for old in os.listdir(OUT):
    if old.endswith('.svg') and old not in files:
        os.remove(os.path.join(OUT, old))
for n, c in files.items():
    open(OUT + n, 'w', encoding='utf-8').write(c)
print(len(files), 'files')
