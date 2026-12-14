"""Build the SVG images used by the profile README.

Edit tools/profile.json, then run:  python3 tools/build_assets.py
Needs Python 3 and Pillow (pip install pillow).
"""
import base64, io, json, os
from PIL import Image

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


import sys
import v3_sections as v3
v3.setup(sys.modules[__name__])


def IMG(name):
    return os.path.join(HERE, 'images', name)


files = {
    'npiub-poster.svg': npiub(), 'unibus-poster.svg': unibus(), 'nirapod-poster.svg': nirapod(),
}
for dark, sfx in ((True, 'dark'), (False, 'light')):
    files[f'bento-{sfx}.svg'] = v3.bento(dark)
    files[f'career-{sfx}.svg'] = v3.career(dark)
    files[f'toolbox-{sfx}.svg'] = v3.orbit(dark)
    files[f'footer-{sfx}.svg'] = footer(dark)
for old in os.listdir(OUT):
    if old.endswith('.svg') and old not in files:
        os.remove(os.path.join(OUT, old))
for n, c in files.items():
    open(OUT + n, 'w', encoding='utf-8').write(c)
print(len(files), 'files')
