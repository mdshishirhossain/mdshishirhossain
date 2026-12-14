"""Build the SVG images used by the profile README.

Edit tools/profile.json, then run:  python3 tools/build_assets.py
Needs Python 3 and Pillow (pip install pillow).
"""
import base64, io, json, re
from PIL import Image

import os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'assets') + os.sep
ICONS = json.load(open(os.path.join(HERE, 'icons.json')))
DATA = json.load(open(os.path.join(HERE, 'profile.json'), encoding='utf-8'))


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
SANS = "'Inter', ui-sans-serif, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, 'SF Mono', SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"


def theme(dark):
    if dark:
        return dict(bg='#07080b', surf='#0f1116', surf2='#151820', line='#1f232c', ink='#f5f5f4', muted='#a1a1aa',
                    faint='#52525b', a1='#c5f25b', a2='#5eead4', a3='#a78bfa', glow=0.55, grid='#ffffff', gridop=0.06)
    return dict(bg='#fbfbf8', surf='#ffffff', surf2='#f4f4f0', line='#e7e5e4', ink='#111113', muted='#57534e',
                faint='#a8a29e', a1='#4d7c0f', a2='#0f766e', a3='#6d28d9', glow=0.22, grid='#000000', gridop=0.06)


REDUCED = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"


def webp_b64(path, size=None, crop=None, q=72):
    im = Image.open(path).convert('RGB')
    if crop:
        im = im.crop(crop)
    if size:
        im = im.resize(size, Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, 'WEBP', quality=q)
    return base64.b64encode(b.getvalue()).decode()


def icon(key, x, y, size, color=None):
    ic = ICONS[key]
    c = color or '#' + ic['hex']
    s = size / 24
    return f'<path transform="translate({x} {y}) scale({s:.4f})" fill="{c}" d="{ic["path"]}"/>'


# ---------------------------------------------------------------- hero
def hero(dark):
    t = theme(dark)
    W, H = 1280, 500
    route = 'M 840 410 L 930 410 L 980 360 L 1060 360 L 1110 310 L 1110 240 L 1170 180 L 1226 180'
    phrases = [esc(r) for r in DATA['roles'][:3]]
    widths = [int(len(r) * 16.9) + 40 for r in DATA['roles'][:3]]
    kt = [
        ('0;0.11;0.30;0.333;1', '0;{w};{w};0;0'),
        ('0;0.333;0.444;0.63;0.666;1', '0;0;{w};{w};0;0'),
        ('0;0.666;0.777;0.96;1', '0;0;{w};{w};0'),
    ]
    role = ''
    for i, (p, w) in enumerate(zip(phrases, widths)):
        k, v = kt[i]
        role += f'''<clipPath id="rc{i}"><rect x="96" y="312" height="50" width="0">
  <animate attributeName="width" dur="9s" repeatCount="indefinite" keyTimes="{k}" values="{v.format(w=w)}"/></rect></clipPath>
<text clip-path="url(#rc{i})" x="98" y="348" font-family="{MONO}" font-size="28" fill="{t['ink']}">{p}<tspan fill="{t['a1']}" class="blink">▍</tspan></text>'''
    pts = [(870, 410, 'below'), (1020, 360, 'below'), (1110, 275, 'left'), (1200, 180, 'live')]
    cl = DATA['career_line'][-4:]
    pts = pts[4 - len(cl):]
    stations = [(x, y, c['year'], esc(c['name']), 'live' if c.get('live') else pos) for (x, y, pos), c in zip(pts, cl)]
    avail = ''
    if DATA.get('availability'):
        a = esc(DATA['availability'])
        aw = int(len(DATA['availability']) * 9.1) + 52
        avail = f'''<g font-family="{MONO}" font-size="15">
  <rect x="{W-64-aw}" y="38" width="{aw}" height="38" rx="19" fill="{t['surf']}" fill-opacity="0.85" stroke="{t['line']}"/>
  <circle class="pulse" cx="{W-64-aw+22}" cy="57" r="5" fill="{t['a1']}"/>
  <text x="{W-64-aw+36}" y="62" fill="{t['ink']}">{a}</text>
</g>'''
    st = ''
    for x, y, yr, name, pos in stations:
        if pos == 'live':
            st += f'''<circle cx="{x}" cy="{y}" r="12" fill="none" stroke="{t['a1']}" stroke-width="2" class="ring"/>
<circle cx="{x}" cy="{y}" r="9" fill="{t['a1']}"/>
<text x="{x+4}" y="{y-58}" text-anchor="end" font-family="{MONO}" font-size="14" letter-spacing="1.5" fill="{t['a1']}">● LIVE · {yr}</text>
<text x="{x+4}" y="{y-30}" text-anchor="end" font-family="{SANS}" font-size="22" font-weight="700" fill="{t['ink']}">{name}</text>'''
        else:
            st += f'<circle cx="{x}" cy="{y}" r="8" fill="{t["bg"]}" stroke="{t["ink"]}" stroke-width="3"/>'
            if pos == 'below':
                st += f'''<text x="{x}" y="{y+36}" text-anchor="middle" font-family="{MONO}" font-size="13" letter-spacing="1.5" fill="{t['muted']}">{yr}</text>
<text x="{x}" y="{y+58}" text-anchor="middle" font-family="{SANS}" font-size="17" font-weight="600" fill="{t['ink']}">{name}</text>'''
            else:
                st += f'''<text x="{x-22}" y="{y-4}" text-anchor="end" font-family="{MONO}" font-size="13" letter-spacing="1.5" fill="{t['muted']}">{yr}</text>
<text x="{x-22}" y="{y+18}" text-anchor="end" font-family="{SANS}" font-size="17" font-weight="600" fill="{t['ink']}">{name}</text>'''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Md. Shishir Hossain — full-stack developer. Career line from BSc CSE in 2022 to npiub.edu.bd going live in December 2026.">
<defs>
  <linearGradient id="nameg" x1="0" x2="1"><stop offset="0" stop-color="{t['a1']}"/><stop offset="1" stop-color="{t['a2']}"/></linearGradient>
  <linearGradient id="lineg" x1="0" x2="1"><stop offset="0" stop-color="{t['a3']}"/><stop offset="0.5" stop-color="{t['a2']}"/><stop offset="1" stop-color="{t['a1']}"/></linearGradient>
  <radialGradient id="b1"><stop offset="0" stop-color="{t['a1']}" stop-opacity="{t['glow']*0.5}"/><stop offset="1" stop-color="{t['a1']}" stop-opacity="0"/></radialGradient>
  <radialGradient id="b2"><stop offset="0" stop-color="{t['a3']}" stop-opacity="{t['glow']*0.55}"/><stop offset="1" stop-color="{t['a3']}" stop-opacity="0"/></radialGradient>
  <radialGradient id="b3"><stop offset="0" stop-color="{t['a2']}" stop-opacity="{t['glow']*0.4}"/><stop offset="1" stop-color="{t['a2']}" stop-opacity="0"/></radialGradient>
  <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r="1.2" fill="{t['grid']}" fill-opacity="{t['gridop']*1.6}"/></pattern>
  <radialGradient id="fadeR" cx="0.7" cy="0.45" r="0.75"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient>
  <mask id="dm"><rect width="{W}" height="{H}" fill="url(#fadeR)"/></mask>
  <clipPath id="card"><rect width="{W}" height="{H}" rx="24"/></clipPath>
  <style>
    .drift1{{animation:d1 18s ease-in-out infinite alternate}} .drift2{{animation:d2 22s ease-in-out infinite alternate}} .drift3{{animation:d3 26s ease-in-out infinite alternate}}
    @keyframes d1{{to{{transform:translate(120px,40px)}}}} @keyframes d2{{to{{transform:translate(-140px,-30px)}}}} @keyframes d3{{to{{transform:translate(60px,-50px)}}}}
    .flow{{stroke-dasharray:6 14;animation:f 1.6s linear infinite}} @keyframes f{{to{{stroke-dashoffset:-40}}}}
    .ring{{transform-box:fill-box;transform-origin:center;animation:r 2s ease-out infinite}} @keyframes r{{0%{{transform:scale(1);opacity:.9}}100%{{transform:scale(2.6);opacity:0}}}}
    .blink{{animation:b 1s steps(1) infinite}} @keyframes b{{50%{{opacity:0}}}}
    .pulse{{animation:p 2s ease-in-out infinite}} @keyframes p{{50%{{opacity:.3}}}}
    .rise{{animation:u .9s cubic-bezier(.2,.7,.2,1) both}} .rise2{{animation:u .9s .15s cubic-bezier(.2,.7,.2,1) both}}
    @keyframes u{{from{{opacity:0;transform:translateY(18px)}}to{{opacity:1;transform:none}}}}
    {REDUCED}
  </style>
</defs>
<g clip-path="url(#card)">
  <rect width="{W}" height="{H}" fill="{t['bg']}"/>
  <circle class="drift1" cx="1000" cy="120" r="360" fill="url(#b1)"/>
  <circle class="drift2" cx="250" cy="430" r="380" fill="url(#b2)"/>
  <circle class="drift3" cx="700" cy="40" r="300" fill="url(#b3)"/>
  <rect width="{W}" height="{H}" fill="url(#dots)" mask="url(#dm)"/>
</g>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="24" fill="none" stroke="{t['line']}"/>
<!-- top bar -->
<text x="64" y="64" font-family="{MONO}" font-size="16" fill="{t['muted']}"><tspan fill="{t['a1']}">~/</tspan>mdshishirhossain <tspan fill="{t['faint']}">— main</tspan></text>
{avail}
<!-- name -->
<g class="rise">
  <text x="60" y="190" font-family="{SANS}" font-size="96" font-weight="800" letter-spacing="-4" fill="{t['ink']}">Md. Shishir</text>
  <text x="60" y="284" font-family="{SANS}" font-size="96" font-weight="800" letter-spacing="-4" fill="url(#nameg)">Hossain<tspan fill="{t['ink']}">.</tspan></text>
</g>
<g class="rise2">
  <text x="64" y="348" font-family="{MONO}" font-size="28" fill="{t['a1']}">›</text>
  {role}
</g>
<text x="64" y="430" font-family="{SANS}" font-size="20" fill="{t['muted']}">A live university website, real-time bus tracking, research fieldwork.</text>
<!-- career line -->
<path d="{route}" fill="none" stroke="{t['line']}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>
<path d="{route}" fill="none" stroke="url(#lineg)" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
<path d="{route}" fill="none" stroke="{t['bg']}" stroke-opacity="0.55" stroke-width="2" class="flow"/>
{st}
<g><circle r="16" fill="{t['a1']}" fill-opacity="0.25"/><circle r="7" fill="{t['ink']}"/>
<animateMotion dur="7s" repeatCount="indefinite" path="{route}"/></g>
</svg>'''


# ---------------------------------------------------------------- metrics
def metrics(dark):
    t = theme(dark)
    W, H = 1280, 190
    tiles = [(m['value'], esc(m['label']), esc(m['source'])) for m in DATA['metrics']]
    tw, gap = 304, 16
    g = ''
    for i, (big, lab, src) in enumerate(tiles):
        x = i * (tw + gap) + 1
        g += f'''<g class="t" style="animation-delay:{i*0.12:.2f}s">
<rect x="{x}" y="1" width="{tw-2}" height="{H-2}" rx="20" fill="{t['surf']}" stroke="{t['line']}"/>
<rect x="{x+24}" y="1" width="56" height="3" rx="1.5" fill="url(#mg)"/>
<text x="{x+24}" y="86" font-family="{SANS}" font-size="56" font-weight="800" letter-spacing="-2" fill="url(#mg)">{big}</text>
<text x="{x+24}" y="124" font-family="{SANS}" font-size="20" font-weight="600" fill="{t['ink']}">{lab}</text>
<text x="{x+24}" y="156" font-family="{MONO}" font-size="14" fill="{t['muted']}">{src}</text></g>'''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="913 automated tests; flagged accessibility issues reduced from 95 to 0; npiub.edu.bd live since December 2026; CGPA 3.83 out of 4.00.">
<defs><linearGradient id="mg" x1="0" x2="1"><stop offset="0" stop-color="{t['a1']}"/><stop offset="1" stop-color="{t['a2']}"/></linearGradient>
<style>.t{{animation:u .8s cubic-bezier(.2,.7,.2,1) both}}@keyframes u{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}{REDUCED}</style></defs>
{g}</svg>'''


# ---------------------------------------------------------------- section titles
def section(dark, num, title, kicker):
    t = theme(dark)
    W, H = 1280, 96
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{title}">
<defs><linearGradient id="sg" x1="0" x2="1"><stop offset="0" stop-color="{t['a1']}"/><stop offset="1" stop-color="{t['a2']}" stop-opacity="0"/></linearGradient>
<style>.w{{animation:w 1.2s cubic-bezier(.2,.7,.2,1) both}}@keyframes w{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}{REDUCED}</style></defs>
<text x="2" y="58" font-family="{MONO}" font-size="18" fill="{t['a1']}">{num}</text>
<text x="52" y="60" font-family="{SANS}" font-size="38" font-weight="800" letter-spacing="-1" fill="{t['ink']}">{title}</text>
<text x="{W-2}" y="58" text-anchor="end" font-family="{MONO}" font-size="16" letter-spacing="1.5" fill="{t['muted']}">{kicker}</text>
<rect class="w" x="2" y="84" width="{W-4}" height="2" fill="url(#sg)" style="transform-origin:0 0"/>
</svg>'''


# ---------------------------------------------------------------- poster helpers
def poster_open(W, H, label, accent, accent2):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{label}">
<defs>
  <radialGradient id="pg" cx="0.85" cy="0" r="0.9"><stop offset="0" stop-color="{accent}" stop-opacity="0.38"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient>
  <radialGradient id="pg2" cx="0" cy="1" r="0.8"><stop offset="0" stop-color="{accent2}" stop-opacity="0.22"/><stop offset="1" stop-color="{accent2}" stop-opacity="0"/></radialGradient>
  <pattern id="pgrid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#ffffff" stroke-opacity="0.045"/></pattern>
  <clipPath id="pc"><rect width="{W}" height="{H}" rx="28"/></clipPath>
  <style>
    .pulse{{animation:p 2s ease-in-out infinite}}@keyframes p{{50%{{opacity:.3}}}}
    .flow{{stroke-dasharray:4 12;animation:f 1.4s linear infinite}}@keyframes f{{to{{stroke-dashoffset:-32}}}}
    .ring{{transform-box:fill-box;transform-origin:center;animation:r 2.2s ease-out infinite}}@keyframes r{{0%{{transform:scale(1);opacity:.8}}100%{{transform:scale(3);opacity:0}}}}
    .float{{animation:fl 6s ease-in-out infinite alternate}}@keyframes fl{{to{{transform:translateY(-10px)}}}}
    {{EXTRA}}
    {REDUCED}
  </style>
</defs>
<g clip-path="url(#pc)"><rect width="{W}" height="{H}" fill="#07080b"/><rect width="{W}" height="{H}" fill="url(#pgrid)"/>
<rect width="{W}" height="{H}" fill="url(#pg)"/><rect width="{W}" height="{H}" fill="url(#pg2)"/>'''


def poster_close(W, H):
    return f'</g><rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="28" fill="none" stroke="#ffffff" stroke-opacity="0.09"/></svg>'


def chips(x, y, items, size=17, pad=14, h=36, gap=10, color='#e4e4e7'):
    s = ''
    cx = x
    for it in items:
        w = int(len(it) * size * 0.6) + pad * 2
        s += f'<rect x="{cx}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="#ffffff" fill-opacity="0.06" stroke="#ffffff" stroke-opacity="0.12"/>'
        s += f'<text x="{cx+pad}" y="{y+h/2+size*0.36:.1f}" font-family="{MONO}" font-size="{size}" fill="{color}">{it}</text>'
        cx += w + gap
    return s


def status(x, y, text, accent, size=17):
    w = int(len(text) * size * 0.6) + 52
    return f'''<rect x="{x}" y="{y}" width="{w}" height="40" rx="20" fill="{accent}" fill-opacity="0.12" stroke="{accent}" stroke-opacity="0.5"/>
<circle class="pulse" cx="{x+22}" cy="{y+20}" r="6" fill="{accent}"/>
<text x="{x+38}" y="{y+26}" font-family="{MONO}" font-size="{size}" font-weight="600" fill="{accent}">{text}</text>'''


# ---------------------------------------------------------------- NPIUB poster
def npiub():
    W, H = 1280, 620
    acc, acc2 = '#818cf8', '#c5f25b'
    home = webp_b64(os.path.join(HERE, 'images', 'npiub-home.webp'), (760, 475), q=74)
    mob = webp_b64(os.path.join(HERE, 'images', 'npiub-mobile.webp'), (220, 476), q=74)
    s = poster_open(W, H, 'NPI University of Bangladesh website — live at npiub.edu.bd since December 2026', acc, acc2).replace('{EXTRA}', '')
    s += f'''
<text x="64" y="92" font-family="{MONO}" font-size="16" letter-spacing="3" fill="{acc}">01 · INSTITUTIONAL PLATFORM</text>
<text x="62" y="164" font-family="{SANS}" font-size="58" font-weight="800" letter-spacing="-2" fill="#fafafa">NPI University</text>
<text x="62" y="228" font-family="{SANS}" font-size="58" font-weight="800" letter-spacing="-2" fill="#fafafa">website</text>
<text x="64" y="276" font-family="{SANS}" font-size="20" fill="#a1a1aa">The official site, rebuilt in Laravel</text>
<text x="64" y="304" font-family="{SANS}" font-size="20" fill="#a1a1aa">and Filament: staff publishing, a</text>
<text x="64" y="332" font-family="{SANS}" font-size="20" fill="#a1a1aa">repeatable legacy importer and</text>
<text x="64" y="360" font-family="{SANS}" font-size="20" fill="#a1a1aa">913 automated tests.</text>
{status(64, 388, esc(DATA['projects']['npiub']['status']), acc2)}
{chips(64, 446, ['Laravel 12', 'Filament 4', 'Tailwind'])}
{chips(64, 492, ['Livewire', 'MySQL', 'Pest'])}
<text x="64" y="574" font-family="{MONO}" font-size="16" fill="#71717a">Read the case study →</text>
<!-- browser -->
<g class="float">
<g transform="translate(520 74)">
  <rect x="-1" y="-1" width="702" height="476" rx="16" fill="none" stroke="{acc}" stroke-opacity="0.35"/>
  <rect width="700" height="474" rx="15" fill="#111318"/>
  <circle cx="22" cy="20" r="6" fill="#ff5f57"/><circle cx="42" cy="20" r="6" fill="#febc2e"/><circle cx="62" cy="20" r="6" fill="#28c840"/>
  <rect x="200" y="9" width="300" height="22" rx="11" fill="#07080b"/>
  <text x="350" y="25" text-anchor="middle" font-family="{MONO}" font-size="13" fill="#a1a1aa">🔒 npiub.edu.bd</text>
  <clipPath id="bc"><rect x="0" y="40" width="700" height="434" rx="0"/></clipPath>
  <image clip-path="url(#bc)" x="0" y="40" width="700" height="437" preserveAspectRatio="xMidYMin slice" href="data:image/webp;base64,{home}"/>
</g>
</g>
<!-- phone -->
<g transform="translate(1040 250)">
  <rect x="-10" y="-10" width="200" height="380" rx="34" fill="#18181b" stroke="#3f3f46" stroke-width="2"/>
  <clipPath id="ph"><rect width="180" height="360" rx="26"/></clipPath>
  <image clip-path="url(#ph)" width="180" height="390" preserveAspectRatio="xMidYMin slice" href="data:image/webp;base64,{mob}"/>
  <rect x="62" y="6" width="56" height="14" rx="7" fill="#0a0a0a"/>
</g>'''
    return s + poster_close(W, H)


# ---------------------------------------------------------------- UniBus poster
def unibus():
    W, H = 640, 760
    acc, acc2 = '#c5f25b', '#5eead4'
    route = 'M 70 560 L 70 470 L 150 390 L 300 390 L 360 330 L 360 230 L 450 140 L 570 140'
    extra = '.bus{offset-path:path("' + route + '");animation:m 8s linear infinite}@keyframes m{from{offset-distance:0%}to{offset-distance:100%}}'
    s = poster_open(W, H, 'UniBus Live — real-time university bus tracking with arrival estimates', acc, acc2).replace('{EXTRA}', '')
    streets = ''.join(f'<path d="M0 {y} H{W}" stroke="#ffffff" stroke-opacity="0.05" stroke-width="10"/>' for y in (180, 300, 470, 560)) + \
              ''.join(f'<path d="M{x} 100 V620" stroke="#ffffff" stroke-opacity="0.05" stroke-width="10"/>' for x in (120, 260, 420, 540))
    stops = [(70, 560, 'Campus'), (225, 390, ''), (360, 280, ''), (570, 140, 'City')]
    sv = ''
    for x, y, n in stops:
        sv += f'<circle cx="{x}" cy="{y}" r="11" fill="#07080b" stroke="{acc}" stroke-width="4"/>'
        if n:
            sv += f'<text x="{x+22 if x<300 else x}" y="{y+6 if x<300 else y+44}" text-anchor="{"start" if x<300 else "middle"}" font-family="{MONO}" font-size="16" fill="#d4d4d8">{n}</text>'
    s += f'''
<text x="44" y="70" font-family="{MONO}" font-size="16" letter-spacing="3" fill="{acc}">02 · REAL-TIME TRANSPORT</text>
<text x="42" y="128" font-family="{SANS}" font-size="52" font-weight="800" letter-spacing="-2" fill="#fafafa">UniBus Live</text>
{streets}
<path d="{route}" fill="none" stroke="#ffffff" stroke-opacity="0.08" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>
<path d="{route}" fill="none" stroke="{acc}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="{route}" fill="none" stroke="#07080b" stroke-width="2" class="flow"/>
{sv}
<g><circle r="26" fill="{acc}" fill-opacity="0.18"/><circle r="15" fill="{acc}"/>
<path d="M-7 -6 h14 a2 2 0 0 1 2 2 v9 h-18 v-9 a2 2 0 0 1 2 -2z M-6 -3 h12 v4 h-12z" fill="#07080b"/>
<animateMotion dur="8s" repeatCount="indefinite" path="{route}"/></g>
<!-- ETA card -->
<g transform="translate(330 420)">
  <rect width="270" height="142" rx="18" fill="#111318" fill-opacity="0.94" stroke="#ffffff" stroke-opacity="0.12"/>
  <text x="20" y="34" font-family="{MONO}" font-size="13" letter-spacing="2" fill="#a1a1aa">NEXT STOP · ETA</text>
  <text x="20" y="80" font-family="{SANS}" font-size="38" font-weight="800" fill="#fafafa">~4 min</text>
  <text x="20" y="112" font-family="{MONO}" font-size="15" fill="{acc}">confidence: high</text>
  <text x="20" y="132" font-family="{MONO}" font-size="12" fill="#71717a">source: GPS device · 6 s ago</text>
</g>
{status(44, 610, esc(DATA['projects']['unibus']['status']), acc)}
{chips(44, 670, ['Next.js', 'React Native', 'Socket.IO', 'Redis'], size=15, h=34, pad=12)}'''
    return s + poster_close(W, H)


# ---------------------------------------------------------------- Nirapod poster
def nirapod():
    W, H = 640, 760
    acc, acc2 = '#fb7185', '#a78bfa'
    extra = ('.on{animation:on 6s steps(1) infinite}.off{animation:off 6s steps(1) infinite}'
             '@keyframes on{0%,49%{opacity:0}50%,100%{opacity:1}}@keyframes off{0%,49%{opacity:1}50%,100%{opacity:0}}'
             '.bar{animation:bar 6s ease-in-out infinite}@keyframes bar{0%{width:150px}50%,100%{width:236px}}')
    s = poster_open(W, H, 'Nirapod — Bangla-first research survey platform with consent and offline recovery', acc, acc2).replace('{EXTRA}', extra)
    rows = [('Consent recorded', 1), ('Background', 1), ('Access', 1), ('Experiences', 0)]
    rv = ''
    for i, (n, ok) in enumerate(rows):
        y = 190 + i * 58
        rv += f'<rect x="20" y="{y}" width="276" height="46" rx="12" fill="#07080b" stroke="#ffffff" stroke-opacity="0.08"/>'
        rv += f'<text x="38" y="{y+29}" font-family="{SANS}" font-size="17" fill="#fafafa">{n}</text>'
        if ok:
            rv += f'<text x="280" y="{y+29}" text-anchor="end" font-family="{MONO}" font-size="14" fill="{acc}">✓</text>'
        else:
            rv += f'<text class="off" x="280" y="{y+29}" text-anchor="end" font-family="{MONO}" font-size="13" fill="#fbbf24">● offline</text>'
            rv += f'<text class="on" x="280" y="{y+29}" text-anchor="end" font-family="{MONO}" font-size="13" fill="{acc}">✓ synced</text>'
    s += f'''
<text x="44" y="70" font-family="{MONO}" font-size="16" letter-spacing="3" fill="{acc}">03 · RESEARCH FIELDWORK</text>
<text x="42" y="128" font-family="{SANS}" font-size="52" font-weight="800" letter-spacing="-2" fill="#fafafa">Nirapod</text>
<!-- phone -->
<g class="float"><g transform="translate(44 166)">
  <rect x="-1" y="-1" width="318" height="418" rx="36" fill="none" stroke="{acc}" stroke-opacity="0.35"/>
  <rect width="316" height="416" rx="35" fill="#111318"/>
  <text x="22" y="50" font-family="{MONO}" font-size="13" letter-spacing="2" fill="#a1a1aa">SECTION 4 / 4</text>
  <g class="off"><text x="294" y="50" text-anchor="end" font-family="{MONO}" font-size="13" fill="#fbbf24">no signal</text></g>
  <g class="on"><text x="294" y="50" text-anchor="end" font-family="{MONO}" font-size="13" fill="{acc}">online</text></g>
  <rect x="22" y="66" width="272" height="8" rx="4" fill="#27272a"/>
  <rect class="bar" x="22" y="66" width="236" height="8" rx="4" fill="{acc}"/>
  <text x="22" y="118" font-family="{SANS}" font-size="20" font-weight="700" fill="#fafafa">Progress is saved</text>
  <text x="22" y="146" font-family="{SANS}" font-size="20" font-weight="700" fill="#fafafa">on the device.</text>
  <g transform="translate(0 0)">{rv}</g>
</g></g>
<!-- export -->
<g transform="translate(380 214)" font-family="{MONO}">
  <text y="0" font-size="13" letter-spacing="2" fill="#a1a1aa">EXPORT</text>
  <text y="38" font-size="16" fill="#fafafa">q12_a <tspan fill="{acc}">0/1</tspan></text>
  <text y="66" font-size="16" fill="#fafafa">q12_b <tspan fill="{acc}">0/1</tspan></text>
  <text y="94" font-size="16" fill="#fafafa">q13   <tspan fill="{acc}">1–5</tspan></text>
  <line x1="0" y1="118" x2="200" y2="118" stroke="#ffffff" stroke-opacity="0.1"/>
  <text y="150" font-size="16" fill="#71717a"><tspan text-decoration="line-through">name</tspan></text>
  <text y="178" font-size="16" fill="#71717a"><tspan text-decoration="line-through">phone</tspan></text>
  <text y="212" font-size="14" fill="{acc}">never exported</text>
  <text y="276" font-size="13" letter-spacing="2" fill="#a1a1aa">CONSENT</text>
  <text y="304" font-size="16" fill="#fafafa">checked first</text>
</g>
{status(44, 610, esc(DATA['projects']['nirapod']['status']), acc)}
{chips(44, 670, ['Next.js', 'TypeScript', 'Prisma', 'PostgreSQL'], size=15, h=34, pad=12)}'''
    return s + poster_close(W, H)


# ---------------------------------------------------------------- journey
def journey(dark):
    t = theme(dark)
    W, H = 1280, 300
    st = [(e['when'], e['title'], e['detail'], e.get('highlight', False)) for e in DATA['journey']]
    if DATA.get('availability'):
        st.append(('NOW', 'Open to roles', DATA['availability'].replace('Open to ', ''), True))
    st = [(a, esc(b), esc(c), h) for a, b, c, h in st]
    x0, x1, y = 150, 1130, 120
    step = (x1 - x0) / (len(st) - 1)
    g = ''
    for i, (yr, a, b, hl) in enumerate(st):
        x = x0 + i * step
        last = i == len(st) - 1
        live = hl
        d = 0.25 + i * 0.22
        col = t['a1'] if live else t['ink']
        g += f'<g class="pop" style="animation-delay:{d:.2f}s">'
        if live:
            g += f'<circle cx="{x}" cy="{y}" r="13" fill="none" stroke="{t["a1"]}" stroke-width="2" class="ring"/>'
            g += f'<circle cx="{x}" cy="{y}" r="11" fill="{t["a1"]}"/>'
        else:
            g += f'<circle cx="{x}" cy="{y}" r="10" fill="{t["bg"]}" stroke="{t["ink"]}" stroke-width="4"/>'
        anchor = 'middle'
        tx = x
        g += f'<text x="{tx}" y="{y-34}" text-anchor="{anchor}" font-family="{MONO}" font-size="16" letter-spacing="1.5" fill="{col}">{yr}</text>'
        g += f'<text x="{tx}" y="{y+52}" text-anchor="{anchor}" font-family="{SANS}" font-size="18" font-weight="700" fill="{t["ink"]}">{a}</text>'
        g += f'<text x="{tx}" y="{y+80}" text-anchor="{anchor}" font-family="{SANS}" font-size="15" fill="{t["muted"]}">{b}</text></g>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Journey: 2022 started BSc CSE; 2026 built UniBus Live and Nirapod; June 2026 began the npiub.edu.bd rebuild; 11 December 2026 npiub.edu.bd went live; now open to roles.">
<defs><linearGradient id="jg" gradientUnits="userSpaceOnUse" x1="150" x2="1130" y1="0" y2="0"><stop offset="0" stop-color="{t['a3']}"/><stop offset="0.5" stop-color="{t['a2']}"/><stop offset="1" stop-color="{t['a1']}"/></linearGradient>
<style>.draw{{stroke-dasharray:1200;animation:dr 1.6s cubic-bezier(.4,0,.2,1) both}}@keyframes dr{{from{{stroke-dashoffset:1200}}to{{stroke-dashoffset:0}}}}
.pop{{animation:pp .6s cubic-bezier(.2,.7,.2,1) both}}@keyframes pp{{from{{opacity:0;transform:translateY(10px)}}to{{opacity:1;transform:none}}}}
.ring{{transform-box:fill-box;transform-origin:center;animation:r 2s ease-out infinite}}@keyframes r{{0%{{transform:scale(1);opacity:.9}}100%{{transform:scale(2.4);opacity:0}}}}
.flow{{stroke-dasharray:4 14;animation:f 1.6s linear infinite}}@keyframes f{{to{{stroke-dashoffset:-36}}}}{REDUCED}</style></defs>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="24" fill="{t['surf']}" stroke="{t['line']}"/>
<path d="M{x0} {y} H{x1}" stroke="{t['line']}" stroke-width="14" stroke-linecap="round"/>
<path class="draw" d="M{x0} {y} H{x1}" stroke="url(#jg)" stroke-width="6" stroke-linecap="round"/>
<path class="flow" d="M{x0} {y} H{x1}" stroke="{t['surf']}" stroke-opacity="0.6" stroke-width="2"/>
<g transform="translate(0 0)">{g}</g>
<text x="640" text-anchor="middle" y="{H-24}" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{t['faint']}">MONTHS SHOWN ONLY WHERE THEY ARE RECORDED</text>
</svg>'''


# ---------------------------------------------------------------- stack
def stack(dark):
    t = theme(dark)
    W = 1280
    groups = [(g['group'], [tuple(it) for it in g['items']]) for g in DATA['stack']]
    dark_icons = {'siNextdotjs', 'siExpress', 'siVercel', 'siSocketdotio', 'siPrisma', 'siMariadb'}
    colw, gap = 240, 20
    rowh = 52
    H = 76 + max(len(items) for _, items in groups) * rowh + 18
    g = ''
    for ci, (title, items) in enumerate(groups):
        x = ci * (colw + gap) + 1
        g += f'<g class="c" style="animation-delay:{ci*0.1:.1f}s">'
        g += f'<rect x="{x}" y="1" width="{colw}" height="{H-2}" rx="20" fill="{t["surf"]}" stroke="{t["line"]}"/>'
        g += f'<text x="{x+22}" y="48" font-family="{MONO}" font-size="14" letter-spacing="2" fill="{t["a1"]}">{title}</text>'
        for ri, (k, name) in enumerate(items):
            y = 76 + ri * rowh
            g += f'<rect x="{x+14}" y="{y}" width="{colw-28}" height="42" rx="12" fill="{t["surf2"]}"/>'
            if k:
                col = t['ink'] if k in dark_icons else None
                g += icon(k, x + 28, y + 10, 22, col)
            else:
                g += f'<rect x="{x+29}" y="{y+11}" width="20" height="20" rx="6" fill="none" stroke="{t["a2"]}" stroke-width="2"/><path d="M{x+34} {y+21} l3 3 l6 -7" fill="none" stroke="{t["a2"]}" stroke-width="2"/>'
            g += f'<text x="{x+62}" y="{y+27}" font-family="{SANS}" font-size="17" font-weight="600" fill="{t["ink"]}">{name}</text>'
        g += '</g>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Tech stack. Backend: PHP, Laravel, Filament, Livewire, Node.js, Express. Frontend: TypeScript, JavaScript, React, Next.js, Tailwind CSS, Alpine.js. Mobile and real-time: React Native, Socket.IO, Redis. Data: PostgreSQL, MySQL, MariaDB, Prisma. Delivery and quality: Git, GitHub Actions, Vercel, Pest, Playwright.">
<defs><style>.c{{animation:u .7s cubic-bezier(.2,.7,.2,1) both}}@keyframes u{{from{{opacity:0;transform:translateY(12px)}}to{{opacity:1;transform:none}}}}{REDUCED}</style></defs>
{g}</svg>'''


def principles(dark):
    t = theme(dark)
    W, H = 1280, 270
    items = [(f'{i+1:02d}', p['title'], p['lines']) for i, p in enumerate(DATA['principles'])]
    cw, gap = 305, 20
    g = ''
    for i, (n, h, lines) in enumerate(items):
        x = i * (cw + gap) + 1
        g += f'<g class="c" style="animation-delay:{i*0.1:.1f}s"><rect x="{x}" y="1" width="{cw-2}" height="{H-2}" rx="20" fill="{t["surf"]}" stroke="{t["line"]}"/>'
        g += f'<text x="{x+26}" y="74" font-family="{SANS}" font-size="44" font-weight="800" fill="url(#pg)">{n}</text>'
        g += f'<text x="{x+26}" y="134" font-family="{SANS}" font-size="21" font-weight="700" fill="{t["ink"]}">{h}</text>'
        for j, l in enumerate(lines):
            g += f'<text x="{x+26}" y="{176+j*28}" font-family="{SANS}" font-size="17" fill="{t["muted"]}">{l}</text>'
        g += '</g>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="How I work: test what could break; keep production reversible; say what data means; be honest about status.">
<defs><linearGradient id="pg" x1="0" x2="1"><stop offset="0" stop-color="{t['a1']}"/><stop offset="1" stop-color="{t['a2']}"/></linearGradient>
<style>.c{{animation:u .7s cubic-bezier(.2,.7,.2,1) both}}@keyframes u{{from{{opacity:0;transform:translateY(12px)}}to{{opacity:1;transform:none}}}}{REDUCED}</style></defs>
{g}</svg>'''


# ---------------------------------------------------------------- footer
def footer(dark):
    t = theme(dark)
    W, H = 1280, 240
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Let's build something people rely on. mdshishirhossain.vercel.app">
<defs><linearGradient id="fg" gradientUnits="userSpaceOnUse" x1="120" x2="1160" y1="0" y2="0"><stop offset="0" stop-color="{t['a1']}"/><stop offset="1" stop-color="{t['a2']}"/></linearGradient>
<radialGradient id="fb" cx="0.5" cy="1" r="0.7"><stop offset="0" stop-color="{t['a1']}" stop-opacity="{t['glow']*0.35}"/><stop offset="1" stop-color="{t['a1']}" stop-opacity="0"/></radialGradient>
<style>.flow{{stroke-dasharray:4 14;animation:f 1.6s linear infinite}}@keyframes f{{to{{stroke-dashoffset:-36}}}}
.ring{{transform-box:fill-box;transform-origin:center;animation:r 2s ease-out infinite}}@keyframes r{{0%{{transform:scale(1);opacity:.9}}100%{{transform:scale(2.6);opacity:0}}}}{REDUCED}</style></defs>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="24" fill="{t['surf']}" stroke="{t['line']}"/>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="24" fill="url(#fb)"/>
<text x="640" y="104" text-anchor="middle" font-family="{SANS}" font-size="50" font-weight="800" letter-spacing="-1.5" fill="{t['ink']}">Let’s build something people <tspan fill="url(#fg)">rely on.</tspan></text>
<path d="M 120 168 H 1160" stroke="{t['line']}" stroke-width="10" stroke-linecap="round"/>
<path d="M 120 168 H 1160" stroke="url(#fg)" stroke-width="4" stroke-linecap="round"/>
<path class="flow" d="M 120 168 H 1160" stroke="{t['surf']}" stroke-width="2"/>
<circle cx="640" cy="168" r="12" fill="none" stroke="{t['a1']}" stroke-width="2" class="ring"/>
<circle cx="640" cy="168" r="10" fill="{t['a1']}"/>
<text x="640" y="212" text-anchor="middle" font-family="{MONO}" font-size="16" letter-spacing="1" fill="{t['muted']}">next stop: your team · mdshishirhossain.vercel.app</text>
</svg>'''


files = {
    'npiub-poster.svg': npiub(), 'unibus-poster.svg': unibus(), 'nirapod-poster.svg': nirapod(),
}
for dark, sfx in ((True, 'dark'), (False, 'light')):
    files[f'hero-{sfx}.svg'] = hero(dark)
    files[f'metrics-{sfx}.svg'] = metrics(dark)
    files[f'journey-{sfx}.svg'] = journey(dark)
    files[f'stack-{sfx}.svg'] = stack(dark)
    files[f'footer-{sfx}.svg'] = footer(dark)
    files[f'principles-{sfx}.svg'] = principles(dark)
    for slug, num, title, kick in (('work', '01', 'Selected work', 'REAL USERS · REAL CONSTRAINTS'),
                                    ('journey', '02', 'The line so far', 'MILESTONES'),
                                    ('stack', '03', 'Toolbox', 'USED ACROSS THESE PROJECTS'),
                                    ('principles', '04', 'How I work', 'FOUR RULES I KEEP')):
        files[f'section-{slug}-{sfx}.svg'] = section(dark, num, title, kick)
ENTRANCE = re.compile(r' class="(rise|rise2|t|pop|c|w|draw)"')
for n, c in files.items():
    open(OUT + n, 'w', encoding='utf-8').write(ENTRANCE.sub('', c))
print(len(files), 'files')
