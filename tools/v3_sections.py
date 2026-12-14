"""Bento header, commit-graph career and orbit toolbox.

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


# ------------------------------------------------------------------ bento
def bento(dark):
    t = h.theme(dark)
    D = h.DATA
    esc, MONO, SANS = h.esc, h.MONO, h.SANS
    W, H = 1280, 760
    g = 16
    cw = (W - 3 * g) / 4
    cx = [round(i * (cw + g)) for i in range(4)]
    dw = round(2 * cw + g)
    r0, r1, r2 = 0, 316, 552
    body = f'''<defs>
<linearGradient id="ng" x1="0" x2="1"><stop offset="0" stop-color="{t['a1']}"/><stop offset="1" stop-color="{t['a2']}"/></linearGradient>
<radialGradient id="au1"><stop offset="0" stop-color="{t['a3']}" stop-opacity="{t['glow']*0.7}"/><stop offset="1" stop-color="{t['a3']}" stop-opacity="0"/></radialGradient>
<radialGradient id="au2"><stop offset="0" stop-color="{t['a1']}" stop-opacity="{t['glow']*0.45}"/><stop offset="1" stop-color="{t['a1']}" stop-opacity="0"/></radialGradient>
<radialGradient id="au3"><stop offset="0" stop-color="{t['a2']}" stop-opacity="{t['glow']*0.4}"/><stop offset="1" stop-color="{t['a2']}" stop-opacity="0"/></radialGradient>
<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r="1.1" fill="{t['grid']}" fill-opacity="{t['gridop']*1.5}"/></pattern>
<clipPath id="cA"><rect x="0" y="0" width="{dw}" height="{r2-g}" rx="26"/></clipPath>
<clipPath id="cB"><rect x="{cx[2]}" y="0" width="{dw}" height="300" rx="26"/></clipPath>
</defs>'''
    # ---- A: identity
    Ah = r2 - g
    body += _tile(0, 0, dw, Ah, t)
    body += f'''<g clip-path="url(#cA)"><circle class="d1" cx="120" cy="470" r="330" fill="url(#au1)"/>
<circle class="d2" cx="560" cy="60" r="300" fill="url(#au2)"/><circle class="d3" cx="380" cy="300" r="240" fill="url(#au3)"/>
<rect width="{dw}" height="{Ah}" fill="url(#dots)"/></g>
<text x="40" y="58" font-family="{MONO}" font-size="16" fill="{t['muted']}"><tspan fill="{t['a1']}">~/</tspan>mdshishirhossain</text>'''
    if D.get('availability'):
        a = D['availability']
        aw = int(len(a) * 8.6) + 50
        body += f'''<rect x="{dw-32-aw}" y="34" width="{aw}" height="36" rx="18" fill="{t['bg']}" fill-opacity="0.6" stroke="{t['line']}"/>
<circle class="pulse" cx="{dw-32-aw+20}" cy="52" r="5" fill="{t['a1']}"/>
<text x="{dw-32-aw+34}" y="57" font-family="{MONO}" font-size="14" fill="{t['ink']}">{esc(a)}</text>'''
    body += f'''<text x="36" y="200" font-family="{SANS}" font-size="86" font-weight="800" letter-spacing="-4" fill="{t['ink']}">Md. Shishir</text>
<text x="36" y="286" font-family="{SANS}" font-size="86" font-weight="800" letter-spacing="-4" fill="url(#ng)">Hossain<tspan fill="{t['ink']}">.</tspan></text>
<text x="40" y="350" font-family="{MONO}" font-size="26" fill="{t['a1']}">›</text>'''
    roles = D['roles'][:3]
    kt = [('0;0.11;0.30;0.333;1', '0;{w};{w};0;0'), ('0;0.333;0.444;0.63;0.666;1', '0;0;{w};{w};0;0'),
          ('0;0.666;0.777;0.96;1', '0;0;{w};{w};0')]
    for i, r in enumerate(roles):
        w = int(len(r) * 15.7) + 40
        k, v = kt[i]
        first = i == 0
        body += f'''<clipPath id="rc{i}"><rect x="66" y="316" height="46" width="{w if first else 0}"><animate attributeName="width" dur="9s" repeatCount="indefinite" keyTimes="{k}" values="{v.format(w=w)}"/></rect></clipPath>
<text clip-path="url(#rc{i})" x="68" y="350" font-family="{MONO}" font-size="26" fill="{t['ink']}">{esc(r)}<tspan fill="{t['a1']}" class="blink">▍</tspan></text>'''
    for j, line in enumerate(_wrap(D['tagline'], 46)):
        body += f'<text x="40" y="{410 + j*30}" font-family="{SANS}" font-size="21" fill="{t["muted"]}">{esc(line)}</text>'
    x = 40
    for c in ['Laravel', 'Next.js', 'React Native', 'PostgreSQL']:
        w = int(len(c) * 9.6) + 30
        body += (f'<rect x="{x}" y="{Ah-66}" width="{w}" height="34" rx="17" fill="{t["bg"]}" fill-opacity="0.5" stroke="{t["line"]}"/>'
                 f'<text x="{x+15}" y="{Ah-43}" font-family="{MONO}" font-size="15" fill="{t["ink"]}">{c}</text>')
        x += w + 10

    # ---- B: live project
    hl = D['highlight']
    bx = cx[2]
    home = h.webp_b64(h.IMG('npiub-home.webp'), (640, 400), q=74)
    body += _tile(bx, 0, dw, 300, t)
    body += f'''<g clip-path="url(#cB)">
<rect x="{bx}" y="0" width="{dw}" height="300" fill="url(#au1)" opacity="0.6"/>
<g transform="translate({bx+330} 46) rotate(-7)">
  <rect x="-2" y="-2" width="384" height="264" rx="14" fill="{t['a3']}" fill-opacity="0.35"/>
  <rect width="380" height="260" rx="12" fill="#111318"/>
  <circle cx="16" cy="15" r="4.5" fill="#ff5f57"/><circle cx="31" cy="15" r="4.5" fill="#febc2e"/><circle cx="46" cy="15" r="4.5" fill="#28c840"/>
  <clipPath id="bs"><rect x="0" y="30" width="380" height="230" rx="0"/></clipPath>
  <image clip-path="url(#bs)" x="0" y="30" width="380" height="238" preserveAspectRatio="xMidYMin slice" href="data:image/webp;base64,{home}"/>
</g></g>
<circle class="pulse" cx="{bx+42}" cy="56" r="6" fill="{t['a1']}"/>
<text x="{bx+58}" y="62" font-family="{MONO}" font-size="15" letter-spacing="2" fill="{t['a1']}">{esc(hl['status'])}</text>
<text x="{bx+34}" y="128" font-family="{SANS}" font-size="44" font-weight="800" letter-spacing="-1.5" fill="{t['ink']}">{esc(hl['title'])}</text>'''
    for j, line in enumerate(hl['lines']):
        body += f'<text x="{bx+36}" y="{172+j*26}" font-family="{SANS}" font-size="18" fill="{t["muted"]}">{esc(line)}</text>'
    body += f'<text x="{bx+36}" y="262" font-family="{MONO}" font-size="15" fill="{t["ink"]}">{esc(hl["since"])} →</text>'

    # ---- C: tests matrix
    m = D['metrics']
    x0 = cx[2]
    body += _tile(x0, r1, round(cw), 220, t)
    body += f'''<text x="{x0+28}" y="{r1+84}" font-family="{SANS}" font-size="62" font-weight="800" letter-spacing="-2" fill="url(#ng)">{esc(m[0]['value'])}</text>
<text x="{x0+30}" y="{r1+116}" font-family="{SANS}" font-size="18" font-weight="600" fill="{t['ink']}">{esc(m[0]['label'])}</text>'''
    for col in range(15):
        for row in range(4):
            body += (f'<rect class="cell" style="animation-delay:{(col*0.12 + row*0.05):.2f}s" x="{x0+30+col*17}" y="{r1+140+row*16}" '
                     f'width="11" height="11" rx="3" fill="{t["a1"]}"/>')
    # ---- D: a11y bars
    x0 = cx[3]
    body += _tile(x0, r1, round(cw), 220, t)
    body += f'''<text x="{x0+28}" y="{r1+84}" font-family="{SANS}" font-size="62" font-weight="800" letter-spacing="-2" fill="url(#ng)">{esc(m[1]['value'])}</text>
<text x="{x0+30}" y="{r1+116}" font-family="{SANS}" font-size="18" font-weight="600" fill="{t['ink']}">{esc(m[1]['label'])}</text>'''
    for i, hh in enumerate([62, 50, 38, 26, 14, 0]):
        bxx = x0 + 32 + i * 42
        base = r1 + 200
        if hh:
            body += f'<rect class="bar" style="animation-delay:{i*0.15:.2f}s" x="{bxx}" y="{base-hh}" width="28" height="{hh}" rx="6" fill="{t["a3"] if i < 3 else t["a2"]}"/>'
        else:
            body += f'<circle cx="{bxx+14}" cy="{base-6}" r="6" fill="{t["a1"]}"/><text x="{bxx+14}" y="{base-20}" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{t["a1"]}">0</text>'
    # ---- E: CGPA ring
    x0 = 0
    body += _tile(x0, r2, round(cw), 208, t)
    cgpa = next((float(x['value']) for x in m if x['label'].startswith('CGPA')), None)
    if cgpa:
        r = 56
        circ = 2 * math.pi * r
        frac = cgpa / 4.0
        ccx, ccy = x0 + 92, r2 + 104
        body += f'''<circle cx="{ccx}" cy="{ccy}" r="{r}" fill="none" stroke="{t['surf2']}" stroke-width="12"/>
<circle cx="{ccx}" cy="{ccy}" r="{r}" fill="none" stroke="url(#ng)" stroke-width="12" stroke-linecap="round" stroke-dasharray="{circ*frac:.1f} {circ:.1f}" transform="rotate(-90 {ccx} {ccy})"/>
<text x="{ccx}" y="{ccy+11}" text-anchor="middle" font-family="{SANS}" font-size="32" font-weight="800" fill="{t['ink']}">{cgpa:.2f}</text>
<text x="{x0+170}" y="{r2+88}" font-family="{SANS}" font-size="22" font-weight="700" fill="{t['ink']}">CGPA</text>
<text x="{x0+170}" y="{r2+116}" font-family="{SANS}" font-size="16" fill="{t['muted']}">out of 4.00</text>
<text x="{x0+170}" y="{r2+140}" font-family="{MONO}" font-size="14" fill="{t['muted']}">BSc CSE</text>'''
    # ---- F: principles carousel
    x0 = cx[1]
    body += _tile(x0, r2, dw, 208, t)
    body += f'<text x="{x0+32}" y="{r2+46}" font-family="{MONO}" font-size="14" letter-spacing="3" fill="{t["a1"]}">HOW I WORK</text>'
    P = D['principles'][:4]
    n = len(P)
    for i, p in enumerate(P):
        cls = 'q q0' if i == 0 else 'q'
        body += f'<g class="{cls}" style="animation-delay:{i*4}s">'
        body += f'<text x="{x0+30}" y="{r2+128}" font-family="{SANS}" font-size="64" font-weight="800" fill="url(#ng)">{i+1:02d}</text>'
        body += f'<text x="{x0+140}" y="{r2+92}" font-family="{SANS}" font-size="24" font-weight="700" fill="{t["ink"]}">{esc(p["title"])}</text>'
        for j, line in enumerate(_wrap(' '.join(p['lines']), 44)[:3]):
            body += f'<text x="{x0+140}" y="{r2+122+j*24}" font-family="{SANS}" font-size="17" fill="{t["muted"]}">{esc(line)}</text>'
        body += '</g>'
        body += (f'<rect x="{x0+dw-32-(n-i)*26}" y="{r2+38}" width="18" height="5" rx="2.5" fill="{t["line"]}"/>'
                 f'<rect class="q{" q0" if i == 0 else ""}" style="animation-delay:{i*4}s" x="{x0+dw-32-(n-i)*26}" y="{r2+38}" width="18" height="5" rx="2.5" fill="{t["a1"]}"/>')
    # ---- G: location
    x0 = cx[3]
    loc = D['location']
    body += _tile(x0, r2, round(cw), 208, t)
    gx, gy = x0 + 252, r2 + 150
    for k in range(-2, 3):
        for l in range(-2, 3):
            if k * k + l * l <= 5:
                body += f'<circle cx="{gx+k*14}" cy="{gy+l*14}" r="2.2" fill="{t["faint"]}"/>'
    body += f'''<circle class="ring" cx="{gx+14}" cy="{gy-6}" r="7" fill="none" stroke="{t['a1']}" stroke-width="2"/>
<circle cx="{gx+14}" cy="{gy-6}" r="6" fill="{t['a1']}"/>
<text x="{x0+28}" y="{r2+50}" font-family="{MONO}" font-size="14" letter-spacing="3" fill="{t['a1']}">{esc(loc['label'])}</text>
<text x="{x0+28}" y="{r2+100}" font-family="{SANS}" font-size="28" font-weight="800" fill="{t['ink']}">{esc(loc['place'])}</text>'''
    for j, line in enumerate(loc['detail'].split(' · ')):
        body += f'<text x="{x0+28}" y="{r2+134+j*22}" font-family="{MONO}" font-size="14" fill="{t["muted"]}">{esc(line)}</text>'

    css = ('.d1{animation:dd1 18s ease-in-out infinite alternate}.d2{animation:dd2 22s ease-in-out infinite alternate}.d3{animation:dd3 26s ease-in-out infinite alternate}'
           '@keyframes dd1{to{transform:translate(110px,-40px)}}@keyframes dd2{to{transform:translate(-120px,50px)}}@keyframes dd3{to{transform:translate(70px,40px)}}'
           '.cell{opacity:.9;animation:cl 2.6s ease-in-out infinite}@keyframes cl{0%,100%{opacity:.9}50%{opacity:.25}}'
           '.bar{transform-box:fill-box;transform-origin:bottom;animation:br 3s ease-in-out infinite}@keyframes br{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.82)}}'
           f'.q{{opacity:0;animation:qq {n*4}s linear infinite}}.q0{{opacity:1}}'
           '@keyframes qq{0%{opacity:0}3%,22%{opacity:1}25%,100%{opacity:0}}'
           '@media (prefers-reduced-motion: reduce){.q{opacity:0}.q0{opacity:1}}')
    label = (f"Md. Shishir Hossain — {esc(', '.join(roles))} {esc(D['tagline'])} "
             f"npiub.edu.bd {esc(hl['since'])}. {esc(m[0]['value'])} {esc(m[0]['label'])}; {esc(m[1]['value'])} {esc(m[1]['label'])}.")
    return _svg(W, H, label, body, css)


# ------------------------------------------------------------------ commit graph
def career(dark):
    t = h.theme(dark)
    D = h.DATA
    esc, MONO, SANS = h.esc, h.MONO, h.SANS
    cg = D['career_graph']
    W, H = 1280, 600
    colors = dict(a1=t['a1'], a2=t['a2'], a3=t['a3'], rose='#fb7185' if dark else '#be123c')
    main = t['a1']
    ym = 350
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
    body = f'''<defs>{glow}<radialGradient id="cgg" cx="0.85" cy="0.6" r="0.6"><stop offset="0" stop-color="{main}" stop-opacity="{t['glow']*0.3}"/><stop offset="1" stop-color="{main}" stop-opacity="0"/></radialGradient></defs>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="26" fill="{t['surf']}" stroke="{t['line']}"/>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="26" fill="url(#cgg)"/>
<text x="48" y="66" font-family="{MONO}" font-size="16" fill="{t['muted']}"><tspan fill="{main}">$</tspan> git log --graph --all</text>
<text x="46" y="122" font-family="{SANS}" font-size="44" font-weight="800" letter-spacing="-1.5" fill="{t['ink']}">Career, as a commit graph</text>
<text x="{W-48}" y="66" text-anchor="end" font-family="{MONO}" font-size="15" fill="{t['muted']}">⎇ main · {merged} branches merged</text>
{lines}{nodes}{labels}
<text x="48" y="{H-30}" font-family="{MONO}" font-size="13" fill="{t['faint']}">each branch is a real project · months shown only where recorded</text>'''
    label = 'Career as a commit graph: ' + '; '.join(
        f"{b['name']} merged as {b['merge']['title']} ({b['merge'].get('sub', '')})" for b in cg['branches'])
    return _svg(W, H, esc(label), body)


# ------------------------------------------------------------------ orbit
def orbit(dark):
    t = h.theme(dark)
    D = h.DATA
    esc, MONO, SANS = h.esc, h.MONO, h.SANS
    W, H = 1280, 660
    ox, oy = 760, 330
    radii = [118, 202, 290]
    durs = [70, 100, 140]
    dark_icons = {'siNextdotjs', 'siExpress', 'siVercel', 'siSocketdotio', 'siPrisma', 'siMariadb'}
    rings = ''
    css = ''
    for ri, ring in enumerate(D['orbit'][:3]):
        r = radii[ri]
        rings += f'<circle cx="{ox}" cy="{oy}" r="{r}" fill="none" stroke="{t["line"]}" stroke-width="1.5" stroke-dasharray="{"2 6" if ri else "0"}"/>'
        items = ring['items']
        grp = f'<g class="o{ri}">'
        for i, (k, name) in enumerate(items):
            ang = (2 * math.pi * i / len(items)) + ri * 0.5
            x, y = ox + r * math.cos(ang), oy + r * math.sin(ang)
            pw = int(len(name) * 8.4) + 50
            col = t['ink'] if k in dark_icons else None
            grp += (f'<g class="u{ri}"><rect x="{x-pw/2:.1f}" y="{y-17:.1f}" width="{pw}" height="34" rx="17" fill="{t["surf"]}" stroke="{t["line"]}"/>'
                    + h.icon(k, round(x - pw / 2 + 11), round(y - 9), 18, col) +
                    f'<text x="{x-pw/2+36:.1f}" y="{y+5:.1f}" font-family="{SANS}" font-size="14" font-weight="600" fill="{t["ink"]}">{esc(name)}</text></g>')
        grp += '</g>'
        rings += grp
        css += (f'.o{ri}{{transform-origin:{ox}px {oy}px;animation:sp {durs[ri]}s linear infinite{" reverse" if ri == 1 else ""}}}'
                f'.u{ri}{{transform-box:fill-box;transform-origin:center;animation:sp {durs[ri]}s linear infinite{"" if ri == 1 else " reverse"}}}')
    css += '@keyframes sp{to{transform:rotate(360deg)}}'
    legend = ''
    for ri, ring in enumerate(D['orbit'][:3]):
        y = 300 + ri * 46
        legend += (f'<circle cx="58" cy="{y-5}" r="6" fill="none" stroke="{t["a1"]}" stroke-width="2" stroke-dasharray="{"2 3" if ri else "0"}"/>'
                   f'<text x="76" y="{y}" font-family="{SANS}" font-size="17" fill="{t["ink"]}"><tspan fill="{t["muted"]}">ring {ri+1}</tspan>  {esc(ring["ring"])}</text>')
    testing = ''
    x = 52
    for tname in D.get('testing', []):
        w = len(tname) * 9 + 28
        testing += (f'<rect x="{x}" y="470" width="{w}" height="32" rx="16" fill="none" stroke="{t["a2"]}"/>'
                    f'<text x="{x+14}" y="491" font-family="{MONO}" font-size="14" fill="{t["a2"]}">{esc(tname)}</text>')
        x += w + 8
    body = f'''<defs><radialGradient id="og" cx="{ox/W:.3f}" cy="0.5" r="0.45"><stop offset="0" stop-color="{t['a3']}" stop-opacity="{t['glow']*0.45}"/><stop offset="1" stop-color="{t['a3']}" stop-opacity="0"/></radialGradient>
<linearGradient id="ng2" x1="0" x2="1"><stop offset="0" stop-color="{t['a1']}"/><stop offset="1" stop-color="{t['a2']}"/></linearGradient></defs>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="26" fill="{t['surf']}" stroke="{t['line']}"/>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="26" fill="url(#og)"/>
<text x="52" y="96" font-family="{MONO}" font-size="15" letter-spacing="3" fill="{t['a1']}">TOOLBOX</text>
<text x="50" y="156" font-family="{SANS}" font-size="46" font-weight="800" letter-spacing="-1.5" fill="{t['ink']}">What the</text>
<text x="50" y="210" font-family="{SANS}" font-size="46" font-weight="800" letter-spacing="-1.5" fill="url(#ng2)">work runs on.</text>
{legend}
<text x="52" y="452" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{t['muted']}">TESTING</text>
{testing}
<text x="52" y="{H-44}" font-family="{SANS}" font-size="14" fill="{t['muted']}">Not every tool was used in every project;</text>
<text x="52" y="{H-24}" font-family="{SANS}" font-size="14" fill="{t['muted']}">each case study lists its own stack.</text>
{rings}
<circle cx="{ox}" cy="{oy}" r="52" fill="{t['bg']}" stroke="url(#ng2)" stroke-width="3"/>
<text x="{ox}" y="{oy+12}" text-anchor="middle" font-family="{SANS}" font-size="34" font-weight="800" letter-spacing="-1" fill="url(#ng2)">SH</text>'''
    names = '; '.join(f"{r['ring']}: " + ', '.join(n for _, n in r['items']) for r in D['orbit'])
    return _svg(W, H, esc('Toolbox. ' + names + '. Testing: ' + ', '.join(D.get('testing', []))), body, css)
