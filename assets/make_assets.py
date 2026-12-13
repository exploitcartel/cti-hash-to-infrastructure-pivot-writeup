#!/usr/bin/env python3
"""Generates the two animated SVG graphics of the README (standard library only).
Run:  python3 make_assets.py   ->  banner.svg, pivot-chain.svg"""
import os, random
HERE = os.path.dirname(os.path.abspath(__file__))
SANS = "'Segoe UI','Helvetica Neue',Arial,sans-serif"
MONO = "Consolas,'SFMono-Regular','Courier New',monospace"
GOLD, ORANGE, RED, CYAN, GREEN, VIOLET, WHITE = '#fbbf24', '#fb923c', '#f43f5e', '#22d3ee', '#34d399', '#a78bfa', '#f8fafc'

STYLE = '''<style>
@keyframes twinkle{0%,100%{opacity:.15}50%{opacity:.9}}
@keyframes flow{to{stroke-dashoffset:-60}}
@keyframes pulse{0%,100%{opacity:.35}50%{opacity:1}}
@keyframes ring{0%{r:10;opacity:.9}100%{r:44;opacity:0}}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}
@keyframes sweep{0%{transform:translateX(-260px)}100%{transform:translateX(1500px)}}
@keyframes type{0%,15%{width:0}60%,100%{width:100%}}
.t1{animation:twinkle 3s ease-in-out infinite}.t2{animation:twinkle 4.1s ease-in-out -1.2s infinite}.t3{animation:twinkle 3.6s ease-in-out -2.2s infinite}
.flow{stroke-dasharray:10 8;animation:flow 1.6s linear infinite}
.pulse{animation:pulse 1.8s ease-in-out infinite}
.ring{animation:ring 2.6s ease-out infinite}.ring2{animation:ring 2.6s ease-out -1.3s infinite}
.b1{animation:bob 5s ease-in-out infinite}.b2{animation:bob 5.8s ease-in-out -1.7s infinite}.b3{animation:bob 6.3s ease-in-out -3s infinite}
.sweep{animation:sweep 8s linear infinite}
</style>'''

def text(x, y, s, size=14, fill='#e5e7eb', weight='normal', anchor='start', family=SANS, spacing=0):
    s = s.replace('&', '&amp;')
    sp = ' letter-spacing="%s"' % spacing if spacing else ''
    return '<text x="%.1f" y="%.1f" font-family="%s" font-size="%s" font-weight="%s" fill="%s" text-anchor="%s"%s>%s</text>' % (x, y, family, size, weight, fill, anchor, sp, s)

def pill(x, y, w, h, label, fill, tc='#0b1020', size=12):
    return ('<rect x="%d" y="%d" width="%d" height="%d" rx="%d" fill="%s"/>' % (x, y, w, h, h // 2, fill)
            + text(x + w / 2, y + h / 2 + size * 0.35, label, size, tc, 'bold', 'middle', MONO))

def stars(n, w, h, seed):
    r = random.Random(seed)
    return '\n'.join('<circle cx="%d" cy="%d" r="%.1f" fill="#e2e8f0" class="t%d"/>' % (r.randint(8, w - 8), r.randint(8, h - 8), r.choice((0.8, 1.1, 1.5)), 1 + i % 3) for i in range(n))

def defs():
    return ('<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0c0a09"/><stop offset="1" stop-color="#1c1410"/></linearGradient>'
            '<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#fbbf24" stop-opacity="0.30"/><stop offset="1" stop-color="#fbbf24" stop-opacity="0"/></radialGradient>'
            '<linearGradient id="sw" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fbbf24" stop-opacity="0"/><stop offset="0.5" stop-color="#fbbf24" stop-opacity="0.13"/><stop offset="1" stop-color="#fbbf24" stop-opacity="0"/></linearGradient>'
            '<filter id="blur"><feGaussianBlur stdDeviation="7"/></filter></defs>')

def svg(w, h, body):
    return '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" role="img">\n%s\n%s\n<rect width="%d" height="%d" rx="18" fill="url(#bg)"/>\n%s\n</svg>\n' % (w, h, w, h, STYLE, defs(), w, h, body)

def node(cx, cy, r, color, label, sub, cls, ringed=False):
    o = ['<g class="%s">' % cls]
    if ringed:
        o.append('<circle cx="%d" cy="%d" r="10" fill="none" stroke="%s" stroke-width="2" class="ring"/>' % (cx, cy, color))
        o.append('<circle cx="%d" cy="%d" r="10" fill="none" stroke="%s" stroke-width="2" class="ring2"/>' % (cx, cy, color))
    o.append('<circle cx="%d" cy="%d" r="%d" fill="%s" opacity="0.22" filter="url(#blur)"/>' % (cx, cy, r + 8, color))
    o.append('<circle cx="%d" cy="%d" r="%d" fill="#0c0a09" stroke="%s" stroke-width="3"/>' % (cx, cy, r, color))
    o.append('<circle cx="%d" cy="%d" r="%d" fill="%s" opacity="0.85"/>' % (cx, cy, r - 12, color))
    o.append(text(cx, cy + r + 24, label, 14, WHITE, 'bold', 'middle', MONO))
    o.append(text(cx, cy + r + 42, sub, 11.5, '#a8a29e', 'normal', 'middle', MONO))
    o.append('</g>')
    return '\n'.join(o)

def banner():
    W, H = 1200, 440
    b = [stars(50, W, H, 4), '<ellipse cx="860" cy="220" rx="380" ry="190" fill="url(#glow)"/>']
    # right side: a hash turning into a chain of nodes
    pts = [(700, 300, GOLD), (820, 190, ORANGE), (950, 270, RED), (1070, 160, VIOLET), (1100, 320, GREEN)]
    for i in range(len(pts) - 1):
        (x1, y1, _), (x2, y2, _) = pts[i], pts[i + 1]
        b.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3" class="flow" opacity="0.9"/>' % (x1, y1, x2, y2, '#fde68a'))
    path = 'M' + ' L'.join('%d,%d' % (x, y) for x, y, _ in pts)
    b.append('<circle r="7" fill="#fff"><animateMotion dur="6s" repeatCount="indefinite" path="%s"/></circle>' % path)
    for i, (x, y, c) in enumerate(pts):
        b.append('<g class="b%d"><circle cx="%d" cy="%d" r="30" fill="%s" opacity="0.2" filter="url(#blur)"/><circle cx="%d" cy="%d" r="20" fill="#0c0a09" stroke="%s" stroke-width="3"/><circle cx="%d" cy="%d" r="9" fill="%s"/></g>' % (1 + i % 3, x, y, c, x, y, c, x, y, c))
    b.append(text(700, 352, '9d1ecbbe...e8', 12, '#fde68a', 'bold', 'middle', MONO))
    b.append('<rect x="0" y="0" width="260" height="%d" fill="url(#sw)" class="sweep"/>' % H)
    b.append(text(58, 108, 'HASH', 78, GOLD, '800', 'start', SANS, 6))
    b.append(text(58, 176, 'TO INFRASTRUCTURE', 44, WHITE, '800', 'start', SANS, 3))
    b.append(text(60, 226, 'One DLL from a Friday-night ticket, followed to a threat actor,', 21, '#d6d3d1'))
    b.append(text(60, 254, 'its C&C server and an Android sample nobody had mentioned.', 21, '#d6d3d1'))
    x = 60
    for lab, col, w in (('CTI TRIAGE', GOLD, 130), ('MGBOT', RED, 104), ('T1123', ORANGE, 100), ('VIRUSTOTAL PIVOT', CYAN, 190)):
        b.append(pill(x, 296, w, 32, lab, col, '#0c0a09', 12)); x += w + 12
    b.append(pill(60, 342, 250, 32, 'DEFANGED IN CYBERCHEF', GREEN, '#052e1c', 12))
    b.append('<circle cx="334" cy="358" r="6" fill="%s" class="pulse"/>' % RED)
    b.append(text(348, 363, 'sample hashed, never executed', 13, '#fca5a5', 'bold', 'start', MONO))
    b.append(text(60, 416, 'exploitcartel', 15, '#78716c', 'bold', 'start', MONO))
    return svg(W, H, '\n'.join(b))

def pivot_chain():
    W, H = 1100, 560
    b = [stars(34, W, H, 9), '<ellipse cx="550" cy="270" rx="500" ry="210" fill="url(#glow)"/>']
    b.append(text(40, 52, 'THE PIVOT CHAIN', 24, WHITE, '800', 'start', SANS, 3))
    b.append(text(40, 80, 'every step used the output of the step before it', 15, '#a8a29e'))
    N = [(110, 210, GOLD, 'DocIntel ticket', 'who shared it', 'b1'), (290, 330, ORANGE, 'pRsm.dll', 'SHA1 9d1ecbbe...', 'b2'),
         (480, 200, RED, 'VirusTotal', 'MgBot, 45 of 64', 'b3'), (670, 330, VIOLET, 'ESET report', 'Evasive Panda', 'b1'),
         (850, 210, CYAN, '122.10.90.12', 'C&C, first seen 2020-09-14', 'b2'), (1000, 340, GREEN, 'Android sample', 'MD5 951f4193...', 'b3')]
    for i in range(len(N) - 1):
        x1, y1 = N[i][0], N[i][1]; x2, y2 = N[i + 1][0], N[i + 1][1]
        b.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#fde68a" stroke-width="3" class="flow" opacity="0.85"/>' % (x1, y1, x2, y2))
    path = 'M' + ' L'.join('%d,%d' % (n[0], n[1]) for n in N)
    b.append('<circle r="8" fill="#fff"><animateMotion dur="9s" repeatCount="indefinite" path="%s"/></circle>' % path)
    for i, (x, y, c, l, s, cl) in enumerate(N):
        b.append(node(x, y, 34, c, l, s, cl, ringed=(i == 5)))
    steps = ['1', '2', '3', '4', '5', '6']
    for i, (x, y, c, l, s, cl) in enumerate(N):
        b.append('<circle cx="%d" cy="%d" r="11" fill="#0c0a09" stroke="%s" stroke-width="2"/>' % (x, y - 52, c))
        b.append(text(x, y - 48, steps[i], 13, c, 'bold', 'middle', MONO))
    b.append('<rect x="40" y="470" width="1020" height="64" rx="14" fill="#1c1917" stroke="#44403c"/>')
    b.append(text(64, 498, 'the surprise', 12, '#a8a29e', 'bold', 'start', MONO, 2))
    b.append(text(64, 522, 'The ticket never mentioned an Android sample. It appeared only after pivoting on the C&C address.', 16, GOLD, 'bold'))
    return svg(W, H, '\n'.join(b))

if __name__ == '__main__':
    for n, f in (('banner.svg', banner), ('pivot-chain.svg', pivot_chain)):
        open(os.path.join(HERE, n), 'w', encoding='utf-8').write(f()); print('wrote', n)
