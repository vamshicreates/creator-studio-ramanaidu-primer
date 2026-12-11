"""Code-drawn cover art for the five guest-lecture cards (OG of Fashion, Tech,
Entertainment, Podcast, Lifestyle). Writes SVG sources to src/art/ and renders
responsive WebP files to assets/img/og-<key>-{640,1280,1920}.webp (4:5).

    python3 src/og_art.py
"""
import os, subprocess, tempfile
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Y, B, O, G, K, W = '#FED933', '#377EF0', '#FE6D2E', '#00AD6F', '#111111', '#FFFFFF'
SW = lambda w: f'stroke="{K}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'
S = f'stroke="{K}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"'


def frame(bg, body, tag, band, ink):
    fs = min(110, 740 / (len(tag) * 0.6))
    grid = ''.join(f'<path d="M{x} 0V1000" />' for x in range(50, 800, 50)) + \
           ''.join(f'<path d="M0 {y}H800" />' for y in range(50, 1000, 50))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 1000" width="800" height="1000">
<rect width="800" height="1000" fill="{bg}"/>
<g stroke="{K}" stroke-opacity=".13" stroke-width="2">{grid}</g>
<g transform="translate(56 34) scale(0.86)">{body}</g>
<defs><filter id="sh" x="-20%" y="-40%" width="140%" height="180%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-color="#000" flood-opacity=".55"/><feDropShadow dx="0" dy="2" stdDeviation="1.5" flood-color="#000" flood-opacity=".45"/></filter></defs>
<text x="400" y="{935 + fs * .36:.0f}" text-anchor="middle" font-family="Inter Tight, Inter, Helvetica, Arial, sans-serif" font-weight="900" font-size="{fs:.0f}" fill="{G if tag == 'Lifestyle' else W}" filter="url(#sh)">{tag}</text>
</svg>'''


def sparkle(x, y, r, c):
    return (f'<path d="M{x} {y-r} Q{x} {y} {x+r} {y} Q{x} {y} {x} {y+r} Q{x} {y} {x-r} {y} Q{x} {y} {x} {y-r}Z" '
            f'fill="{c}" {S}/>')


def fashion():
    dress = (f'<path d="M352 330 L340 250 M448 330 L460 250" {S} fill="none"/>'
             f'<path d="M340 330 Q400 372 460 330 L470 520 Q560 690 600 850 Q400 900 200 850 Q240 690 330 520Z" fill="{O}" {S}/>'
             f'<rect x="326" y="505" width="148" height="38" rx="6" fill="{K}"/>'
             + ''.join(f'<circle cx="{x}" cy="{y}" r="11" fill="{W}"/>' for x, y in
                       [(320, 640), (400, 610), (480, 640), (280, 760), (360, 730), (440, 730), (520, 760), (400, 820)]))
    hanger = (f'<path d="M400 238 V205 Q400 170 430 170 Q458 170 458 145 Q458 118 430 118 Q405 118 402 140" {S} fill="none"/>'
              f'<path d="M400 238 L230 320 Q220 330 235 332 H565 Q580 330 570 320Z" fill="{W}" {S}/>')
    scissors = (f'<g transform="translate(640 640) rotate(-25)">'
                f'<path d="M-22 18 L30 -170 L14 -168 L-34 10Z" fill="{W}" {S}/>'
                f'<path d="M22 18 L-30 -170 L-14 -168 L34 10Z" fill="{W}" {S}/>'
                f'<circle cx="0" cy="-40" r="7" fill="{K}"/>'
                f'<circle cx="-30" cy="50" r="30" fill="{B}" {S}/><circle cx="30" cy="50" r="30" fill="{B}" {S}/>'
                f'<circle cx="-30" cy="50" r="12" fill="{Y}" {S}/><circle cx="30" cy="50" r="12" fill="{Y}" {S}/></g>')
    body = (f'<circle cx="400" cy="560" r="300" fill="{W}" {S}/>' + hanger + dress + scissors
            + sparkle(160, 300, 38, W) + sparkle(650, 260, 28, B) + sparkle(150, 760, 26, O))
    return frame(Y, body, 'Fashion', B, W)


def tech():
    code = ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="18" rx="9" fill="{c}"/>' for x, y, w, c in [
        (240, 345, 120, K), (380, 345, 160, O), (270, 385, 200, K), (270, 425, 90, G), (380, 425, 130, K),
        (300, 465, 170, B), (270, 505, 110, K), (240, 545, 60, K)])
    laptop = (f'<rect x="190" y="300" width="420" height="300" rx="16" fill="{K}" {S}/>'
              f'<rect x="215" y="322" width="370" height="256" rx="6" fill="{Y}"/>' + code +
              f'<rect x="315" y="545" width="16" height="22" fill="{K}"/>'
              f'<path d="M120 610 H680 L650 670 H150Z" fill="{W}" {S}/><path d="M350 610 H450 V625 H350Z" fill="{K}"/>')
    pins = ''.join(f'<path d="M{a}" {S}/>' for a in
                   [f'{x} 740 V715' for x in (560, 590, 620)] + [f'{x} 850 V875' for x in (560, 590, 620)]
                   + [f'535 {y} H510' for y in (765, 795, 825)] + [f'645 {y} H670' for y in (765, 795, 825)])
    chip = pins + f'<rect x="535" y="740" width="110" height="110" rx="10" fill="{O}" {S}/><rect x="565" y="770" width="50" height="50" fill="{K}"/>'
    circuit = (f'<path d="M150 820 H300 L340 780 H420 M150 880 H360 L390 850 H470" {S} fill="none"/>'
               f'<circle cx="150" cy="820" r="14" fill="{W}" {S}/><circle cx="150" cy="880" r="14" fill="{W}" {S}/>'
               f'<circle cx="420" cy="780" r="14" fill="{G}" {S}/><circle cx="470" cy="850" r="14" fill="{Y}" {S}/>')
    cursor = f'<path d="M560 180 L560 290 L588 262 L610 305 L630 295 L608 252 L645 250Z" fill="{W}" {S}/>'
    return frame(B, laptop + chip + circuit + cursor + sparkle(180, 220, 30, Y), 'Tech', Y, B)


def entertainment():
    import math
    pts = []
    for i in range(24):
        r = 330 if i % 2 == 0 else 250
        a = math.pi * 2 * i / 24 - math.pi / 2
        pts.append(f'{400 + r * math.cos(a):.1f} {540 + r * math.sin(a):.1f}')
    burst = f'<path d="M{" L".join(pts)}Z" fill="{Y}" {S}/>'
    stripes = ''.join(f'<path d="M{215 + i * 80} 470 L{255 + i * 80} 470 L{225 + i * 80} 530 L{185 + i * 80} 530Z" fill="{W}"/>' for i in range(5))
    board = (f'<rect x="190" y="470" width="420" height="300" rx="10" fill="{K}" {S}/>' + stripes +
             f'<path d="M190 530 H610" {S}/>'
             f'<rect x="230" y="580" width="340" height="2" fill="{W}"/><rect x="230" y="650" width="340" height="2" fill="{W}"/>'
             f'<rect x="230" y="720" width="340" height="2" fill="{W}"/>'
             f'<rect x="400" y="560" width="2" height="180" fill="{W}"/>')
    top = (f'<g transform="rotate(-18 195 465)"><rect x="190" y="405" width="420" height="60" rx="8" fill="{K}" {S}/>'
           + ''.join(f'<path d="M{225 + i * 80} 405 L{265 + i * 80} 405 L{235 + i * 80} 465 L{195 + i * 80} 465Z" fill="{W}"/>' for i in range(5))
           + f'</g><circle cx="196" cy="466" r="14" fill="{O}" {S}/>')
    reel = (f'<circle cx="640" cy="230" r="80" fill="{W}" {S}/>' +
            ''.join(f'<circle cx="{640 + 42 * math.cos(a):.1f}" cy="{230 + 42 * math.sin(a):.1f}" r="16" fill="{K}"/>'
                    for a in [k * math.pi / 2.5 for k in range(5)]) + f'<circle cx="640" cy="230" r="9" fill="{K}"/>')
    star = lambda cx, cy, r, c: f'<path d="M' + ' L'.join(
        f'{cx + (r if i % 2 == 0 else r * .45) * math.cos(math.pi * i / 5 - math.pi / 2):.1f} {cy + (r if i % 2 == 0 else r * .45) * math.sin(math.pi * i / 5 - math.pi / 2):.1f}'
        for i in range(10)) + f'Z" fill="{c}" {S}/>'
    return frame(O, burst + board + top + reel + star(150, 860, 50, W) + star(660, 870, 34, B) + star(140, 240, 30, G), 'Entertainment', B, W)


def podcast():
    waves = ''.join(
        f'<path d="M{400 - r} {420 - r * .7} Q{400 - r * 1.25} 420 {400 - r} {420 + r * .7}" stroke="{c}" stroke-width="16" stroke-linecap="round" fill="none"/>'
        f'<path d="M{400 + r} {420 - r * .7} Q{400 + r * 1.25} 420 {400 + r} {420 + r * .7}" stroke="{c}" stroke-width="16" stroke-linecap="round" fill="none"/>'
        for r, c in [(190, W), (250, Y), (310, K)])
    grille = ''.join(f'<path d="M335 {y} H465" stroke="{K}" stroke-width="5"/>' for y in range(300, 520, 34))
    mic = (f'<rect x="320" y="230" width="160" height="320" rx="80" fill="{W}" {S}/>' + grille +
           f'<rect x="318" y="410" width="164" height="30" fill="{O}" {S}/>'
           f'<path d="M260 420 V470 Q260 620 400 620 Q540 620 540 470 V420" {SW(14)} fill="none"/>'
           f'<path d="M400 620 V760" {SW(14)}/>'
           f'<path d="M290 790 Q290 760 330 760 H470 Q510 760 510 790 V800 H290Z" fill="{K}" {S}/>')
    onair = (f'<rect x="270" y="855" width="260" height="70" rx="35" fill="{O}" {S}/>'
             f'<circle cx="310" cy="890" r="12" fill="{W}"/>'
             f'<text x="420" y="903" text-anchor="middle" font-family="Inter Tight, Inter, Helvetica, Arial, sans-serif" font-weight="800" font-size="34" letter-spacing="3" fill="{W}">ON AIR</text>')
    return frame(G, waves + mic + onair, 'Podcast', W, G)


def lifestyle():
    import math
    rays = ''.join(f'<path d="M{400 + 250 * math.cos(a):.1f} {330 + 250 * math.sin(a):.1f} L{400 + 300 * math.cos(a):.1f} {330 + 300 * math.sin(a):.1f}" {SW(12)}/>'
                   for a in [k * math.pi / 8 for k in range(16)])
    sun = rays + f'<circle cx="400" cy="330" r="210" fill="{Y}" {S}/>'
    cup = (f'<path d="M200 560 H440 L420 820 Q418 850 390 850 H250 Q222 850 220 820Z" fill="{B}" {S}/>'
           f'<path d="M438 610 Q510 610 505 680 Q500 745 425 745" {SW(14)} fill="none"/>'
           f'<path d="M206 600 H434" stroke="{W}" stroke-width="14"/>'
           f'<path d="M180 870 H460" {SW(12)}/>'
           + ''.join(f'<path d="M{x} 520 Q{x - 25} 480 {x} 445 Q{x + 25} 410 {x} 375" {S} fill="none"/>' for x in (270, 320, 370)))
    leaves = ''.join(
        f'<path d="M600 700 Q{600 + dx * .4} {700 + dy * .6} {600 + dx} {700 + dy} Q{600 + dx * .8} {700 + dy * .2} 600 700Z" fill="{G}" {S}/>'
        for dx, dy in [(-110, -110), (100, -130), (-30, -200), (60, -220), (130, -40), (-130, -20)])
    plant = leaves + f'<path d="M530 700 H670 L650 860 H550Z" fill="{O}" {S}/><path d="M520 700 H680 V735 H520Z" fill="{O}" {S}/>'
    return frame(W, sun + cup + plant + sparkle(140, 220, 32, O) + sparkle(680, 140, 26, B), 'Lifestyle', G, W)


ART = {'fashion': fashion, 'tech': tech, 'entertainment': entertainment, 'podcast': podcast, 'lifestyle': lifestyle}

if __name__ == '__main__':
    os.makedirs(f'{ROOT}/src/art', exist_ok=True)
    for key, fn in ART.items():
        svg = f'{ROOT}/src/art/og-{key}.svg'
        open(svg, 'w').write(fn())
        for w in (640, 1280, 1920):
            with tempfile.NamedTemporaryFile(suffix='.png') as t:
                subprocess.run(['rsvg-convert', '-w', str(w), '-h', str(w * 5 // 4), svg, '-o', t.name], check=True)
                Image.open(t.name).convert('RGB').save(f'{ROOT}/assets/img/og-{key}-v3-{w}.webp', quality=88, method=6)
        print('rendered', key)
