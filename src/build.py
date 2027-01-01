"""Static page generator for Creators' Studio by Ramanaidu (Primer-style redesign).

Run:  python3 src/build.py      (writes the .html pages into the repo root)
No build step on Vercel: the generated HTML is committed.
"""
import json, os, html as H
from legal import EMAIL, MAIL, UPDATED, PRIVACY, TERMS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIMS = json.load(open(os.path.join(ROOT, 'src', 'dims.json')))
SITE = 'https://creatorstudiobyrfs.com'
import hashlib as _hl
_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_ver = lambda rel: _hl.md5(open(os.path.join(_ROOT, rel), 'rb').read()).hexdigest()[:10]
CSS_V, JS_V = _ver('assets/css/style.css'), _ver('assets/js/main.js')
VID_V, POSTER_V = _ver('assets/video/creator-school.mp4'), _ver('assets/video/creator-school-poster.webp')

def e(s): return H.escape(s, quote=True)

def img(name, alt, sizes='(max-width: 820px) 100vw, 50vw', eager=False, pos=None, widths=(640, 1280, 1920)):
    w, h = DIMS[name]
    srcset = ', '.join(f'/assets/img/{name}-{x}.webp {x}w' for x in widths)
    style = f' style="object-position:{pos}"' if pos else ''
    load = 'fetchpriority="high" loading="eager"' if eager else 'loading="lazy"'
    return (f'<img src="/assets/img/{name}-1280.webp" srcset="{srcset}" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{e(alt)}" {load} decoding="async"{style}>')

def cover(name, alt, cls='', **kw):
    return f'<div class="cover img-rv {cls}">{img(name, alt, **kw)}</div>'

def graph(cells, cls=''):
    # cells: list of (col,row,colour)
    sq = ''.join(f'<i class="c-{c}" style="left:calc(var(--cell)*{x});top:calc(var(--cell)*{y})"></i>' for x, y, c in cells)
    return f'<div class="graph {cls}" aria-hidden="true">{sq}</div>'

DIAG = '<svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><line x1="0" y1="0" x2="100" y2="100" stroke="#000" stroke-width="1" vector-effect="non-scaling-stroke"/></svg>'
DIAG2 = '<svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><line x1="100" y1="0" x2="0" y2="100" stroke="#000" stroke-width="1" vector-effect="non-scaling-stroke"/></svg>'

ICONS = {
 'briefcase': '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
 'book': '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>',
 'scissors': '<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><line x1="20" y1="4" x2="8.12" y2="15.88"/><line x1="14.47" y1="14.48" x2="20" y2="20"/><line x1="8.12" y1="8.12" x2="12" y2="12"/>',
 'store': '<path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"/><line x1="3" y1="6" x2="21" y2="6"/><path d="M16 10a4 4 0 0 1-8 0"/>',
 'users': '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
 'video': '<polygon points="23 7 16 12 23 17 23 7"/><rect x="1" y="5" width="15" height="14" rx="2"/>',
 'camera': '<path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/>',
 'star': '<polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/>',
 'trending': '<polyline points="23 6 13.5 15.5 8.5 10.5 1 18"/><polyline points="17 6 23 6 23 12"/>',
 'calendar': '<rect x="3" y="4" width="18" height="18" rx="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/>',
 'award': '<circle cx="12" cy="8" r="7"/><polyline points="8.21 13.89 7 23 12 20 17 23 15.79 13.88"/>',
 'check': '<path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/>',
 'send': '<line x1="22" y1="2" x2="11" y2="13"/><polygon points="22 2 15 22 11 13 2 9 22 2"/>',
 'dollar': '<line x1="12" y1="1" x2="12" y2="23"/><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/>',
 'zap': '<polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>',
 'mic': '<path d="M12 1a3 3 0 0 0-3 3v8a3 3 0 0 0 6 0V4a3 3 0 0 0-3-3z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" y1="19" x2="12" y2="23"/>',
 'flag': '<path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z"/><line x1="4" y1="22" x2="4" y2="15"/>',
 'quote': '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
 'eye': '<path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/><circle cx="12" cy="12" r="3"/>',
 'heart': '<path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/>',
 'share': '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><line x1="8.59" y1="13.51" x2="15.42" y2="17.49"/><line x1="15.41" y1="6.51" x2="8.59" y2="10.49"/>',
 'sliders': '<line x1="4" y1="21" x2="4" y2="14"/><line x1="4" y1="10" x2="4" y2="3"/><line x1="12" y1="21" x2="12" y2="12"/><line x1="12" y1="8" x2="12" y2="3"/><line x1="20" y1="21" x2="20" y2="16"/><line x1="20" y1="12" x2="20" y2="3"/><line x1="1" y1="14" x2="7" y2="14"/><line x1="9" y1="8" x2="15" y2="8"/><line x1="17" y1="16" x2="23" y2="16"/>',
 'layers': '<polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/>',
}
import itertools
_ICC = itertools.cycle(['c-y', 'c-b', 'c-o', 'c-g'])
def ico(n, cls=''):
    cls = f'{cls} {next(_ICC)}'.strip()
    return f'<span class="ic {cls}" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{ICONS[n]}</svg></span>'

APPLY = '/apply'

# ---------------------------------------------------------------- chrome
MENU = [
    ('Why Creators’ Studio', 'var(--yellow)', [('/why-us', 'Why Ramanaidu Studios'), ('/why-create', 'Why become a creator')]),
    ('The Program', 'var(--blue)', [('/syllabus', 'Syllabus · 7 modules'), ('/syllabus#curriculum', 'The 12-week sprint'), ('/creators', 'Creators who made it big')]),
    ('Mentors', 'var(--orange)', [('/mentors', 'Mentors & masterclasses')]),
    ('Admissions', 'var(--green)', [('/who-is-this-for', 'Who it is for'), ('/admissions', 'Key dates'), ('/admissions#apply', 'Apply & tuition'), ('/faqs', 'FAQs')]),
]

def nav():
    groups = ''.join(
        f'<div><details><summary>{t}<span class="pl" aria-hidden="true"></span></summary><ul style="--c:{c}">'
        + ''.join(f'<li><a href="{h}">{l}</a></li>' for h, l in links) + '</ul></details></div>'
        for t, c, links in MENU)
    return f'''<header class="nav">
  <div class="navbox">
    <a class="brand" href="/" aria-label="Creators' Studio by Ramanaidu, home"><img src="/assets/logo-nav.svg" alt="Creators' Studio by Ramanaidu" width="3047" height="905"></a>
    <div class="blocks" aria-hidden="true"><i></i><i class="y"></i><i></i><i class="o"></i><i class="b"></i><i class="b"></i></div>
    <button class="burger" id="burger" aria-expanded="false" aria-controls="menu" aria-label="Open menu"><span></span></button>
    <div class="menu" id="menu" aria-hidden="true">
      <nav aria-label="Site">{groups}<div><a class="solo" href="/">Home</a></div></nav>
      <div class="mbtns"><a class="btn fill" href="{APPLY}">Apply for Cohort 1</a><a class="btn" href="/syllabus">See the syllabus</a></div>
    </div>
  </div>
  <div class="nav-cta"><a class="tl" href="/syllabus">Syllabus</a><a class="tl" href="/creators">Creators</a><a class="tl" href="/mentors">Mentors</a><a class="btn" href="{APPLY}">Apply now</a></div>
</header>
<div class="scrim" id="scrim"></div>'''

def cta_band(title, sub, extra=''):
    return f'''<section class="sec" aria-label="Apply">
  <div class="cta-band">
    <div class="stripe"></div>
    <div class="diag">{DIAG2}</div>
    <div class="mid">
      <h2 class="d3 rv">{title}</h2>
      <p class="rv d1s">{sub}</p>
      <div class="btns rv d2s" style="justify-content:center"><a class="btn fill" href="{APPLY}">Apply for Cohort 1</a>{extra}</div>
    </div>
    {graph([(1,3,'y'),(2,3,'y'),(1,7,'o'),(4,6,'b')])}
  </div>
  <div class="cta-foot"><div></div><div></div><div></div></div>
</section>'''

def footer():
    return f'''<footer class="foot">
  <div class="l">
    <a class="logo" href="/" aria-label="Home"><img src="/assets/logo-ink.svg" alt="Creators' Studio by Ramanaidu. Built and operated by Melbourne MAMA Creative Space" width="3047" height="1090" loading="lazy"></a>
    <div class="cols">
      <div><h4>Explore</h4>
        <a href="/why-us">Why Ramanaidu Studios</a><a href="/why-create">Why create</a><a href="/syllabus">Syllabus</a><a href="/syllabus#curriculum">Curriculum</a><a href="/creators">Creators</a></div>
      <div><h4>&nbsp;</h4>
        <a href="/mentors">Mentors</a><a href="/who-is-this-for">Who it is for</a><a href="/admissions">Admissions</a><a href="/faqs">FAQs</a><a href="{APPLY}">Apply</a></div>
    </div>
    <div class="small">
      <p><b style="font-weight:500">Creators’ Studio by Ramanaidu</b><br>Ramanaidu Studios, Jubilee Hills, Hyderabad (Est. 1964)</p>
      <p style="margin-top:10px">Email: {MAIL}</p>
      <p style="margin-top:10px">Built &amp; operated by <b style="font-weight:500">Melbourne MAMA Creative Space</b></p>
    </div>
    <div class="base"><span>© 2026–2027 Creators’ Studio by Ramanaidu. All Rights Reserved.</span><span class="legal-links"><a href="/privacy">Privacy Policy</a><a href="/terms">Terms &amp; Conditions</a></span><span>Cohort 1 · Begins February 2027</span></div>
  </div>
</footer>'''

FONTS = 'https://fonts.googleapis.com/css2?family=Federo&family=Inter+Tight:wght@400;500;600&display=swap'

def page(path, title, desc, body, og='campus-front'):
    url = SITE + ('' if path == '/' else path)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/img/{og}-1280.webp">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/federo-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/inter-tight-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/style.css?v={CSS_V}">
</head>
<body>
<a class="sr" href="#main">Skip to content</a>
{nav()}
<main id="main">
{body}
</main>
{footer()}
<script src="/assets/js/main.js?v={JS_V}" defer></script>
</body>
</html>
'''

FAQ_TITLE = '<span style="color:var(--blue)">F.A.Q About Creators’ Studio.</span>'

def phero(crumb, title, lead, image, alt, cells=((1,1,'y'),(0,3,'o'),(2,4,'b')), pos=None):
    return f'''<section class="phero">
  <div class="phero-grid">
    {graph(list(cells))}
    <div class="txt">
      <p class="crumbs rv"><a href="/">Home</a> / {crumb}</p>
      <h1 class="d2 rv d1s">{title}</h1>
      <p class="lead rv d2s">{lead}</p>
    </div>
    {cover(image, alt, sizes='(max-width: 820px) 100vw, 40vw', eager=True, pos=pos)}
  </div>
</section>'''

def head(eyebrow, title, lead='', c='var(--orange)', side='', cls=''):
    lp = f'<p class="lead rv d2s">{lead}</p>' if lead else ''
    if side:
        return f'<div class="sec-head sh2 {cls}"><div style="display:grid;gap:clamp(14px,1.4vw,22px)"><p class="eyebrow rv" style="--c:{c}">{eyebrow}</p><h2 class="d2 rv d1s">{title}</h2></div><div class="rv d2s">{side}</div></div>'
    return f'<div class="sec-head {cls}"><p class="eyebrow rv" style="--c:{c}">{eyebrow}</p><h2 class="d2 rv d1s">{title}</h2>{lp}</div>'

# ---------------------------------------------------------------- sections
def s_hero():
    return f'''<section class="hero" aria-labelledby="hero-h">
  <div class="hero-band illus">
    {img('hello-aspiring-creators-uw', 'Hello Aspiring Creators: a microphone, camera, clapperboard, ring light, headphones, notepad and phone tripod on a glass shelf', sizes='(max-width: 820px) 210vw, 100vw', eager=True, widths=(640, 1280, 1920, 2560, 3840))}
  </div>
  <div class="hero-grid">
    {graph([(3,0,'b'),(2,4,'y'),(0,5,'o')], 'in')}
    <div class="mid">
      <h1 class="d1 rv" id="hero-h">India’s First <span class="ul-y">Creator Incubator</span>, Built Inside <span class="tx-g">Ramanaidu Studios</span>.</h1>
      <p class="rv d1s">12 weeks on a real studio lot. The best creators get backed.</p>
      <div class="btns rv d2s" style="justify-content:center"><a class="btn fill" href="{APPLY}">Apply for Cohort 1</a><a class="btn" href="/syllabus">See the syllabus</a></div>
      <p class="meta rv d3s"><span><b>Cohort 1</b> begins February 2027</span><span>Apply free by 31 Jan 2027</span></p>
    </div>
    <div class="diag">{DIAG}</div>
    <div class="stripe"></div>
  </div>
</section>'''

MENTORS = [
    ('suresh', 'D. Suresh Babu', 'Managing Director, Suresh Productions & Ramanaidu Studios'),
    ('rana', 'Rana Daggubati', 'Actor, Producer, Spirit Media'),
]

def s_mentors(sid='mentors'):
    rows = ''.join(f'''<div class="row draw" style="--rw:{w}">
      <div class="k rv"><span class="num muted">Mentor {i+1}</span><h3 class="d4">{n}</h3></div>
      <div class="v rv d1s"><p>{r}</p><p class="small muted">Direct mentorship &amp; masterclasses</p></div>
      {cover(k, n, sizes='(max-width: 820px) 100vw, 22vw')}
    </div>''' for i, (k, n, r) in enumerate(MENTORS) for w in [('50%', '100%')[i]])
    return f'''<section class="sec" id="{sid}" aria-labelledby="men-h">
  <div class="railed pad-t">
    <div class="sec-head"><p class="eyebrow rv" style="--c:var(--blue)">Direct mentorship &amp; masterclasses</p><h2 class="d2 rv d1s" id="men-h">Brains Behind<br>The Cohort.</h2></div>
  </div>
  <div class="rows">{rows}</div>
</section>'''

GUESTS = [
    ('og-fashion-v4', 'OG Of Fashion', 'Fashion creator', 4, 'Building a fashion and style brand people follow'),
    ('og-tech-v4', 'OG Of Tech', 'Tech creator', 6, 'Explaining tech simply: reviews, tutorials and trust'),
    ('og-entertainment-v4', 'OG Of Entertainment', 'Entertainment creator', 8, 'Creating entertainment that people watch, laugh at and share'),
    ('og-podcast-v4', 'OG Of Podcast', 'Podcast host', 11, 'Starting a podcast and growing loyal listeners'),
    ('og-lifestyle-v4', 'OG Of Lifestyle', 'Lifestyle creator', 12, 'Turning everyday life into content people come back to'),
]

def s_masterclasses():
    cards = ''.join(f'''<article class="mc">{cover(k, n, sizes='(max-width: 820px) 70vw, 22vw')}
      <div class="info"><span class="num">Week {w} · Guest lecture {i+1}</span><h3 class="d4">{n}</h3><p class="small muted">{r}</p><p class="small"><b>Topic:</b> {t}</p><p class="small muted hm">2-hour interaction with the cohort</p></div></article>''' for i, (k, n, r, w, t) in enumerate(GUESTS))
    return f'''<section class="sec pad" id="masterclasses" aria-labelledby="mc-h">
  <div class="strip-head" style="padding-top:0">
    <p class="eyebrow rv" style="--c:var(--yellow)">Guest lectures · 5 working creators</p>
    <h2 class="d2 rv d1s" id="mc-h">Learn From <span style="color:var(--blue)">Creators</span><br>Who Are Doing It Now.</h2>
  </div>
  <div data-rail>
    <div class="mrail rv">{cards}</div>
    <div class="rail-ctrl"><span class="small muted">Five 2-hour Sunday sessions, in weeks 4, 6, 8, 11 and 12</span><div class="arrows"><button data-dir="-1" aria-label="Previous">←</button><button data-dir="1" aria-label="Next">→</button></div></div>
  </div>
</section>'''

def s_brands():
    brands = [
        ('Kingdom of White', 'https://kingdomofwhite.com/cdn/shop/files/Logo_1_c10dad6c-20b7-41b9-aea2-802278a1ccc6.png?crop=center&height=89&v=1763111153&width=400', 'lg-img lg-dark', 'Fashion'),
        ('Mivi', 'https://www.mivi.in/assets/mivi-logo-navbar.png', 'lg-img', 'Audio'),
        ('Curapod', '/assets/img/brands/curapod.svg', 'lg-img', 'Health tech'),
        ('Nude Cosmetics', None, 'lg-txt', 'Beauty'),
        ('Broadway Lifestyle &amp; Experience', 'https://broadwaylive.in/static/assets/static/broadway-footer-logo.18241cc16189.jpg', 'lg-img lg-dark', 'Retail experience'),
        ('Localoka', 'https://www.localokalife.com/public/images/popup-logo.png', 'lg-img', 'Local lifestyle'),
    ]
    cells = ''
    for name, src, cls, cat in brands:
        plain = name.replace('&amp;', '&')
        mark = (f'<img src="{src}" alt="{plain} logo" loading="lazy" decoding="async" referrerpolicy="no-referrer">' if src
                else f'<span class="wm">{name}</span>')
        cells += f'<div class="brand {cls}"><div class="logo">{mark}</div><p class="small muted">{cat}</p></div>'
    steps = ''.join(f'<li><div class="top"><span class="num muted">{i+1}</span>{ico(["store", "send", "video"][i])}</div><b>{t}</b><span class="small muted">{d}</span></li>' for i, (t, d) in enumerate([
        ('Pick a brand', 'Choose a brand you like and come up with ideas, scripts and concepts in your own style.'),
        ('Pitch it', 'When we are confident in your idea, we share it with the brand.'),
        ('Make it', 'If the brand likes it, you execute the video, with real exposure and a portfolio piece.'),
    ]))
    return f'''<section class="sec" id="brands" aria-labelledby="br-h">
  <div class="railed pad-t">
    <div class="sec-head sh2"><div style="display:grid;gap:clamp(14px,1.4vw,22px)"><p class="eyebrow rv" style="--c:var(--orange)">Create for brands</p><h2 class="d2 rv d1s" id="br-h" style="color:var(--blue)">Content Creation Is Not Just For Yourself.</h2></div>
    <p class="lead rv d2s hm">Pick a brand you like and create for it in your own style. If the brand likes your idea, you make it together, so you get hands-on experience and exposure working with brands.</p></div>
    <div class="cells brands rv" style="--n:3">{cells}</div>
    <ol class="brand-steps rv">{steps}</ol>
  </div>
</section>'''

def s_why_exists(sid='suresh'):
    cats = ''.join(f'<span>{c}</span>' for c in 'Comedy Food Tech Finance Fashion Travel Music Podcasts Education Gaming'.split())
    quad = [
        ('y', 'quote', 'Statement', 'Individual creators are the <mark>new studios.</mark>',
         '<p class="small hm">Hence we have pioneered a curriculum in content creation for the new age digitalpreneurs.</p><p class="small"><b style="font-weight:500">D. Suresh Babu</b><br>Managing Director, Suresh Productions &amp; Ramanaidu Studios</p>'),
        ('b', 'star', 'Belief', 'Creators Are The <mark>Next Superstars.</mark>',
         '<p class="small hm">D. Suresh Babu believes the biggest stars of the next decade will be content creators, standing alongside the film stars this studio has made for 60 years.</p>'),
        ('o', 'layers', 'Opportunity', 'Film Is <mark>One Kind</mark> Of Content.',
         f'<p class="small hm">Cinema is one format. Creators can build across many categories at once, and Creators’ Studio brings all of them under one roof.</p><div class="chips hm">{cats}</div>'),
        ('g', 'flag', 'Promise', 'We Back The Next <mark>Generation Of Creators.</mark>',
         '<p class="small hm">Six decades of storytelling, a real studio lot and working mentors, put to work for people who want to create.</p>'),
    ]
    q = ''.join(f'<div class="{c} rv d{i}s"><div class="top"><span class="num adv-tag">{lab}</span>{ico(ic)}</div><span class="grow"></span><h3 class="d3">{h}</h3>{body}</div>' for i, (c, ic, lab, h, body) in enumerate(quad))
    return f'''<section class="sec pad-b" id="{sid}" aria-labelledby="why-h">
  <div class="railed pad-t">
    <div class="sec-head sh2" style="padding-bottom:clamp(40px,5vw,80px)"><div style="display:grid;gap:clamp(14px,1.4vw,22px)"><p class="eyebrow rv" style="--c:var(--green)">Why Creators’ Studio exists</p><h2 class="d2 rv d1s" id="why-h">Why Ramanaidu Studios Started <span class="tx-g">Creators’ Studio</span>.</h2></div>
    <p class="lead rv d2s hm">Ramanaidu Studios has made films for 60 years. Creators’ Studio is the studio’s own answer to a new kind of storytelling, where individual creators are the new studios.</p></div>
  </div>
  <div class="cells quad">{q}</div>
</section>'''

def s_legacy(sid='legacy'):
    return f'''<section class="sec pad-b" id="{sid}" aria-labelledby="leg-h">
  <div class="railed" style="padding-top:clamp(56px,7vw,120px)">
    <div class="blocks-head">
      <div style="display:grid;gap:clamp(14px,1.4vw,22px)"><p class="eyebrow rv" style="--c:var(--yellow)">The Ramanaidu Studios legacy</p>
      <h2 class="d2 rv d1s" id="leg-h">60 Years In Films. Then A Film School. Now, <span style="color:var(--green)">Creators’ Studio.</span></h2></div>
      <p class="rv d2s hm">Dr. D. Ramanaidu started Suresh Productions in 1964. The same lot that made more than 150 films in 13 Indian languages now opens its doors to content creators.</p>
    </div>
  </div>
  <div class="bgrid lg3">
    <article class="card rv"><span class="num">1 · 1964 · Films</span><div class="lg-logo"><img src="/assets/img/logos/suresh-productions-logo.png" alt="Suresh Productions logo" width="324" height="386" loading="lazy" decoding="async"></div><div class="t"><h3 class="d4">Suresh Productions</h3><p>Dr. D. Ramanaidu produces Ramudu Bheemudu with N.T. Rama Rao, the banner’s first film. More than 150 films in 13 Indian languages follow.</p></div></article>
    <article class="card rv d1s"><span class="num">2 · Then · Film school</span><div class="lg-logo"><img src="/assets/img/logos/ramanaidu-film-school-logo.png" alt="Ramanaidu Film School logo" width="901" height="414" loading="lazy" decoding="async"></div><div class="t"><h3 class="d4">Ramanaidu Film School</h3><p>The studio starts training the next generation of filmmakers on a working lot.</p></div></article>
    <article class="card y rv d2s"><span class="num">3 · Now · Creators’ Studio</span><div class="lg-logo"><img src="/assets/logo-ink.svg" alt="Creators’ Studio by Ramanaidu logo" width="3047" height="1090" loading="lazy" decoding="async"></div><div class="t"><h3 class="d4">Creators’ Studio</h3><p>The same lot opens its doors to content creators. Cohort 1 begins February 2027.</p></div></article>
  </div>
</section>'''

def s_lot(sid='lot'):
    chips = ''.join(f'<span>{c}</span>' for c in ['Stage 01', 'Bay 04', 'Sony FX', 'Lighting', 'Audio'])
    return f'''<section class="sec" id="{sid}" aria-labelledby="lot-h">
  <div class="split">
    <div class="txt">
      <div class="top">
        <p class="eyebrow rv" style="--c:var(--blue)">The lot · Ramanaidu Studios, Jubilee Hills</p>
        <h2 class="d3 rv d1s" id="lot-h">Shoot On The Real Lot.</h2>
        <p class="rv d2s">Weeks 9 and 10 are full-day production shoots on Stage 01 and Bay 04. Studio gear is provided on the lot, so a smartphone is enough to start.</p>
        <div class="chips rv d3s">{chips}</div>
      </div>
      <div class="rv"><a class="btn" href="{APPLY}">Book your spot</a></div>
    </div>
    <div class="media">{cover('studio-space', 'A student crew shooting with a cinema camera on the lot', sizes='(max-width: 820px) 100vw, 50vw')}</div>
  </div>
</section>'''

def s_advantages(sid='advantages'):
    adv = [
        ('The Complete Ramanaidu Studios School', 'You learn inside Ramanaidu Studios, with its stages, its gear and 60 years of craft. Not a classroom that borrows the name.', ''),
        ('Become A Ramanaidu Studios Alumnus', 'Graduate as an alumnus of Ramanaidu Studios, a name the Telugu film industry has trusted since 1964.', ''),
        ('Create Content Inside The Studio', 'Shoot your own content within the Ramanaidu Studios space, on the same lot where films are made.', 'y'),
    ]
    cells = ''.join(f'<div class="{c} rv d{i}s"><div class="top"><span class="num adv-tag">Advantage {i+1}</span>{ico(["building" if False else "award", "star", "camera"][i])}</div><span class="grow"></span><h3 class="d4">{t}</h3><p class="small">{p}</p></div>' for i, (t, p, c) in enumerate(adv))
    steps = [('Create', 'Make your content in the cohort and inside the studio.'),
             ('Get Incubated', 'The standout creators get incubated by Ramanaidu Studios.'),
             ('Become A Partner', 'Partner with us on your content creation journey.'),
             ('Join The Network', 'Stay associated with the Ramanaidu Studios network.')]
    st = ''.join(f'<div class="{"o" if i==1 else ""} rv d{i%4}s"><div class="top"><span class="num adv-tag">Step {i+1}</span>{ico(["camera", "zap", "users", "flag"][i])}</div><span class="grow"></span><h3 class="d4">{t}</h3><p class="small">{p}</p></div>' for i, (t, p) in enumerate(steps))
    return f'''<section class="sec pad-b" id="{sid}" aria-labelledby="adv-h">
  <div class="railed pad-t">{head('The Ramanaidu Studios advantage', 'Why Join This Cohort At Ramanaidu Studios.', side='<p class="lead hm">Others teach. We incubate. This cohort puts you inside Ramanaidu Studios, and keeps you connected long after the course ends.</p>', c='var(--yellow)')}</div>
  <div class="cells" style="--n:3">{cells}</div>
  <div class="sec-head sh2" style="padding-top:clamp(64px,8vw,140px)"><h2 class="d2 inc-h rv d1s"><span class="inc-if">From Cohort</span> To Partner.</h2><p class="lead rv d2s hm">Creators whose style stands out get incubated by Ramanaidu Studios and partner with us on their content creation journey.</p></div>
  <div class="cells two-sm" style="--n:4">{st}</div>
  <div class="wrap rv" style="padding-top:clamp(28px,3vw,48px)"><a class="btn fill" href="{APPLY}">Apply for Cohort 1</a></div>
</section>'''

REASONS = [('Star Fame, On Their Own Terms', 'Creators build a name that people recognise and trust. Their audiences follow them for who they are.'),
           ('Income From Brand Deals And Beyond', 'Brands pay creators to reach their audience. Sponsorships, partnerships, products and services all grow from the same community.'),
           ('Recognition That Lasts', 'Audiences know their faces, their voices and their work.'),
           ('Creative Independence', 'They choose their topics, set their own schedule and work their own way.'),
           ('A Voice That Is Heard', 'Their ideas reach an audience that listens and responds.')]

def s_why(sid='why'):
    li = ''.join(f'<li class="rv">{ico(["star", "dollar", "award", "flag", "mic"][i], "sm")}<h3 class="d4">{t}</h3><p>{p}</p></li>' for i, (t, p) in enumerate(REASONS))
    return f'''<section class="sec pad-b" id="{sid}" aria-labelledby="wc-h">
  <div class="railed pad-t">{head('Why create', 'Why You Should Become A Content Creator.', side='<p class="lead">Creators are the new superstars.</p>', c='var(--blue)')}</div>
  <div class="wrap" style="margin-bottom:clamp(28px,3vw,50px)"><div class="video has-video rv" data-video>
    <video src="/assets/video/creator-school.mp4?v={VID_V}" poster="/assets/video/creator-school-poster.webp?v={POSTER_V}" preload="none" playsinline controls aria-label="Why become a content creator: Creators’ Studio film"></video>
    <button class="play" aria-label="Play the Creators’ Studio film"></button><span class="lbl">Watch · Why create · 0:41</span></div></div>
  <ol class="reasons">{li}</ol>
</section>'''

def s_join(sid='join'):
    steps = [('By 31 Jan 2027', 'Apply', 'Applications are open now. Applying costs nothing.', True),
             ('Selection', 'Get Selected', 'Formal selection decides who joins Cohort 1.', False),
             ('12 weeks', 'Learn & Create', 'Script, shoot, edit and publish, with full-day shoots on the lot.', False)]
    li = ''.join(f'<li class="rv d{i%4}s{" hl" if h else ""}"><div class="top"><span class="num muted">{i+1}</span>{ico(["send", "check", "video"][i])}</div><span class="when">{w}</span><h3 class="d4">{t}</h3><p class="small">{p}</p></li>' for i, (w, t, p, h) in enumerate(steps))
    return f'''<section class="sec pad-b" id="{sid}" aria-labelledby="join-h">
  <div class="railed pad-t">{head('How to become a creator', 'Join The Cohort.', side='<p class="lead">Learn and create content the right way.</p>', c='var(--green)')}</div>
  <ol class="steps" style="--n:3">{li}</ol>
  <div class="wrap btns rv" style="padding-top:clamp(28px,3vw,48px)"><a class="btn fill" href="{APPLY}">Apply for Cohort 1</a><a class="btn" href="/syllabus">See what you will learn</a></div>
</section>'''

def s_orange(sid='orange'):
    stats = [('15,500', 'Content creator labs proposed for schools and colleges', 'o'),
             ('20 lakh', 'Professionals India’s AVGC sector may need by 2030', ''),
             ('2–2.5M', 'Monetised creators in India today', ''),
             ('$1T+', 'Consumer spending creators could influence by 2030, up from $350–400B now', 'y')]
    cells = ''.join(f'<div class="{c} rv d{i}s"><div class="top"><span class="big">{n}</span>{ico(["book", "briefcase", "video", "trending"][i])}</div><span class="grow"></span><p class="stat-t">{t}</p></div>' for i, (n, t, c) in enumerate(stats))
    know = ['Creators already influence more than 30% of Indian consumers’ buying decisions.',
            'Revenue for India’s creator ecosystem could grow from $20–25 billion to $100–125 billion by 2030.',
            'Today, about 90% of that revenue comes from brands, so the skills to work with brands matter.']
    kl = ''.join(f'<li class="rv"><span class="num">{i+1}</span><p class="d4" style="grid-column:2/-1">{k}</p></li>' for i, k in enumerate(know))
    return f'''<section class="sec pad-b" id="{sid}" aria-labelledby="or-h">
  <div class="railed pad-t">
    <div class="sec-head sh2"><div style="display:grid;gap:clamp(14px,1.4vw,22px)"><p class="eyebrow rv" style="--c:var(--orange)">The orange economy</p><h2 class="d2 rv d1s" id="or-h">How The Creator Economy Will Shape India.</h2></div>
    <div class="rv d2s" style="display:grid;gap:14px"><p>The orange economy is the part of the economy built on creativity: content, film, music, animation, gaming, comics and live events.</p><p class="hm">In the Union Budget 2026–27, the Government of India named it a growth priority and proposed AVGC Content Creator Labs in 15,000 secondary schools and 500 colleges, set up with the Indian Institute of Creative Technologies, Mumbai.</p><p class="small muted hm">Government of India · Union Budget 2026–27, 1 Feb 2026</p></div></div>
  </div>
  <div class="cells stats" style="--n:4">{cells}</div>
  <div class="sec-head" style="padding-top:clamp(48px,5vw,90px);padding-bottom:clamp(18px,2vw,30px)"><h2 class="d2 rv" style="color:var(--orange)">What You Should Know.</h2></div>
  <ol class="reasons">{kl}</ol>
  <p class="wrap small muted hm" style="padding-top:18px;max-width:70em">Sources: Union Budget 2026–27 speech (1 Feb 2026), as reported by ANI, Business Today and Inc42; BCG, “From Content to Commerce: Mapping India’s Creator Economy” (WAVES 2025).</p>
</section>'''

CAT_ICONS = ['briefcase', 'book', 'scissors', 'store']
BEST_ICONS = ['briefcase', 'book', 'users']
BEST = [('1', 'Keep your job', 'No need to quit anything. Class is on Sundays, so your week stays yours.', 'y'),
        ('2', 'Learn and get better', 'Learn the craft, publish between classes, and improve with feedback every week.', 'b'),
        ('3', 'Build a base', 'Over months, grow an audience in the content space, in your own domain.', 'g')]

CATS = [dict(id='for-professionals', img='creator-room', name='Working Professionals', inc='Software engineers, marketers, designers, accountants', c='var(--yellow)',
             line='You have a job you know well. Build a content base beside it without quitting.',
             rows=[('You are', 'Someone in tech, marketing, finance, design or another job, who wants a creator side-base.'),
                   ('For example', 'A software engineer who explains tech in simple Telugu, or a marketer who breaks down campaigns.'),
                   ('How it fits your week', 'Class on Sundays, and publishing in the hours between, around your work.'),
                   ('You leave with', 'A niche from your own field, a calendar that fits around work, and your first published pieces.')]),
        dict(id='for-teachers', img='demo-day', name='Teachers & Experts', inc='School teachers, tutors, trainers, coaches', c='var(--blue)',
             line='You already explain well. Learn to do it on camera and reach many more people.',
             rows=[('You are', 'Someone who teaches, coaches or advises: a school teacher, tutor, trainer or coach.'),
                   ('For example', 'A school teacher who turns lessons into short videos that students can watch anywhere.'),
                   ('What you add', 'Scripting, shooting and editing, so your teaching reaches beyond a single classroom.'),
                   ('You leave with', 'A script-to-publish workflow, comfort on camera, and a plan to earn from classes, courses or consulting.')]),
        dict(id='for-makers', img='studio-space', name='Makers', inc='Tailors, cooks, artists, craftspeople', c='var(--orange)',
             line='You make things by hand. Your daily work is already the story people want to see.',
             rows=[('You are', 'A tailor, cook, artist or craftsperson who works with their hands every day.'),
                   ('For example', 'A tailor who shows how each outfit is made, from cloth to finished piece.'),
                   ('How it fits your week', 'Film your work as you do it. The craft is the content, so there is little extra to invent.'),
                   ('You leave with', 'A way to show your process, a steady posting habit, and an audience that can become customers.')]),
        dict(id='for-owners', img='founder-content', name='Business Owners', inc='Salons, restaurants, clinics, shops', c='var(--green)',
             line='You run a business and want customers to know you, not just see your ads.',
             rows=[('You are', 'The owner of a salon, restaurant, clinic or shop who wants to speak to customers directly.'),
                   ('For example', 'A clinic owner who answers patients’ common questions on camera.'),
                   ('What you add', 'Making simple videos in-house, and briefing creators well when you work with them.'),
                   ('You leave with', 'A content engine for your business, trust with customers, and a clear creator brief.')])]

WHO_URL = '/who-is-this-for'

def s_whofor_full(sid='who-detail'):
    best = ''.join(f'<div class="{c} rv d{i}s"><div class="top"><span class="big">{n}</span>{ico(BEST_ICONS[i])}</div><span class="grow"></span><h3 class="d4">{t}</h3><p class="small">{p}</p></div>' for i, (n, t, p, c) in enumerate(BEST))
    cards = ''.join(f'''<article class="profile rv d{i}s">{cover(k["img"], k["name"], sizes='(max-width: 820px) 100vw, 25vw')}
      <div class="body"><span class="num muted">Profile {i+1}</span><h3 class="d4">{H.escape(k["name"])}</h3><ul style="--c:{k["c"]}"><li>{k["inc"]}</li></ul><a class="btn" href="#{k["id"]}" style="align-self:flex-start">See details</a></div></article>''' for i, k in enumerate(CATS))
    det = ''.join(f'''<article class="cat rv" id="{k["id"]}"><div class="k" style="background:{k["c"]}"><div class="top"><span class="num">Profile {i+1}</span>{ico(CAT_ICONS[i])}</div><h3 class="d3">{H.escape(k["name"])}</h3><p>{k["line"]}</p></div><dl class="cd">{''.join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in k["rows"])}</dl></article>''' for i, k in enumerate(CATS))
    return f'''<section class="sec pad-b" id="{sid}" aria-labelledby="who-h">
  <div class="cells" style="--n:3">{best}</div>
  <div class="sec-head sh2" style="padding-top:clamp(64px,8vw,140px)"><div style="display:grid;gap:clamp(14px,1.4vw,22px)"><p class="eyebrow rv" style="--c:var(--orange)">Four kinds of people this fits</p><h2 class="d2 rv d1s">Find Your Door In.</h2></div><p class="lead rv d2s">Keep your day work, learn on Sundays, publish in between, and build your content base over time.</p></div>
  <div class="profiles p4">{cards}</div>
  <div class="cats">{det}</div>
</section>'''

def s_whofor(sid='who'):
    cols = ['y', 'b', 'o', 'g']
    cs = ''.join(f'<a class="{cols[i]} rv d{i}s" href="{WHO_URL}#{k["id"]}"><div class="top"><span class="big">{i+1}</span>{ico(CAT_ICONS[i])}</div><span class="grow"></span><h3 class="d4">{H.escape(k["name"])}</h3><p class="small">{k["inc"]}</p></a>' for i, k in enumerate(CATS))
    return f'''<section class="sec pad-b" id="{sid}" aria-labelledby="who-h">
  <div class="railed pad-t">{head('Who it is for', 'Who We’re Looking For.', side='<p class="lead">Anyone, in any domain, alongside their job.</p>', c='var(--green)')}</div>
  <div class="cells" style="--n:4">{cs}</div>
  <div class="wrap btns rv" style="padding-top:clamp(28px,3vw,48px)"><a class="btn fill" href="{WHO_URL}">Learn more</a><a class="btn" href="{APPLY}">Apply for Cohort 1</a></div>
</section>'''

def s_admissions(sid='admissions'):
    dates = [('1 Nov', 'Applications', 'Applications open', '2026'), ('31 Jan', 'Applications', 'Applications close', '2027'),
             ('Feb', 'Week 1', 'Cohort begins', '2027')]
    dl = ''.join(f'<li class="rv"><span class="d4">{a}</span><span class="small muted" style="text-transform:uppercase;letter-spacing:.06em">{b}</span><span>{c}</span><span class="num">{y}</span></li>' for a, b, c, y in dates)
    return f'''<section class="sec pad-b" id="{sid}" aria-labelledby="adm-h">
  <div class="railed pad-t"><div class="sec-head sh2"><div style="display:grid;gap:clamp(14px,1.4vw,22px)"><p class="eyebrow rv" style="--c:var(--yellow)">Key dates</p><h2 class="d2 rv d1s" id="adm-h">Cohort 1.</h2></div><p class="lead rv d2s">Twelve weeks from first idea to published work at Ramanaidu Studios.</p></div></div>
  <ol class="dates">{dl}</ol>
</section>'''

_FLOW = [('y', 'send', '1', 'Apply', 'Free. Closes 31 Jan 2027'), ('b', 'check', '2', 'Get selected', 'Formal selection'),
         ('g', 'calendar', '3', 'Start Cohort 1', 'Feb 2027')]
APPLY_FLOW = '<div class="flow" role="list">' + ''.join(
    f'<div class="fs {c} rv d{i%4}s" role="listitem"><span class="num">{n}</span>{ico(ic)}<div><h3 class="d4">{t}</h3><p class="small">{d}</p></div></div>'
    for i, (c, ic, n, t, d) in enumerate(_FLOW)) + '</div>'

def s_apply():
    return f'''<section class="sec" id="apply" aria-labelledby="tui-h">
  <div class="split rev">
    <div class="media">{APPLY_FLOW}</div>
    <div class="txt">
      <div class="top">
        <p class="eyebrow rv" style="--c:var(--yellow)">Admissions</p>
        <h2 class="d3 rv d1s" id="tui-h">Apply First.<br>Get Accepted Into The Cohort.</h2>
        <p class="lead rv d2s">The application is free. Get accepted through formal selection to become part of Cohort 1.</p>
        <ul class="small rv d3s" style="display:grid;gap:8px"><li>Applications close <b style="font-weight:500">31 Jan 2027</b></li><li>Cohort 1 begins <b style="font-weight:500">February 2027</b> at Ramanaidu Studios, Hyderabad</li><li>Questions? Email {MAIL}</li></ul>
      </div>
      <div class="btns rv"><a class="btn fill" href="{APPLY}">Apply for Cohort 1</a><a class="btn" href="/faqs">Read the FAQs</a></div>
    </div>
  </div>
</section>'''

FAQS = [('Who is this for?', 'Anyone who wants to become a creator in their own domain while keeping their job: working professionals, teachers and experts, makers, and business owners.'),
        ('Do I need equipment or followers?', 'No. A smartphone is enough to start. Studio gear (Sony FX, lighting, audio) is provided on the lot.'),
        ('Do I shoot at Ramanaidu Studios?', 'Yes. Weeks 9 and 10 are full-day production shoots on Stage 01 and Bay 04.'),
        ('Is AI included?', 'Yes. Ethical AI for ideation, transcription indexing, and editing automation, keeping your creative judgment in charge.'),
        ('How does payment work?', 'The application is free. Tuition is paid only after formal selection.'),
        ('Who owns the content made in the cohort?', 'Creators’ Studio owns all content created or shot within the cohort, and may use it for marketing. Work you made before the cohort stays yours. See the <a class="ml" href="/terms#cohort-content">Terms &amp; Conditions</a>.'),
        ('How do I contact you?', f'Email us at {MAIL}.')]

def s_faq(sid='faq', h=True):
    items = ''.join(f'<details class="rv"{" open" if i==0 else ""}><summary><span class="d4">{q}</span><span class="pl" aria-hidden="true"></span></summary><p class="a">{a}</p></details>' for i, (q, a) in enumerate(FAQS))
    top = f'<div class="railed pad-t">{head("FAQs", FAQ_TITLE, side="<p class=lead>Ask away. Here is what applicants ask us most.</p>", c="var(--blue)")}</div>' if h else '<div class="pad-t"></div>'
    return f'<section class="sec pad-b" id="{sid}" aria-labelledby="faq-h">{top}<div class="faq">{items}</div></section>'

def s_explore():
    return f'''<section class="sec pad-b" id="explore" aria-labelledby="exp-h">
  <div class="railed pad-t">{head('Explore Creators’ Studio', 'Go Deeper.', side='<p class="lead">Two more things to look at before you apply.</p>', c='var(--orange)')}</div>
  <div class="explore">
    <a class="xcard rv" href="/syllabus"><span class="num">1</span><div style="display:grid;gap:12px"><h3 class="d3">The Syllabus.</h3><p>Seven modules, from content fundamentals to collaborating with real brands.</p><span class="go"><span>Explore</span><span>→</span></span></div></a>
    <a class="xcard rv d1s" href="/creators"><span class="num">2</span><div style="display:grid;gap:12px"><h3 class="d3">Creators Who Made It Big.</h3><p>Telugu, Hindi and international creators who started at zero.</p><span class="go"><span>Explore</span><span>→</span></span></div></a>
  </div>
</section>'''

FINAL = lambda: cta_band('Be The First To <span class="ul-pencil">Crack</span><br>The Creator Code.', 'Don’t just create content. Learn to create value.', '<a class="btn" href="/syllabus">See the syllabus</a>')

# ---------------------------------------------------------------- syllabus
def s_learn():
    path = [('Learn', 'Four stages, seven modules', 'k'), ('Understand', 'Content, platforms, yourself', 'c-y'), ('Create', 'Script to promote', 'c-b'), ('Grow', 'Niche & consistency', 'c-o'), ('Monetise', 'Revenue streams', 'c-g')]
    p = ''.join(f'<div class="{c} rv d{i%4}s"><span class="d3 pth">{"→ " if i else ""}{t}</span><span class="psub">{s}</span></div>' for i, (t, s, c) in enumerate(path))
    def ml(items, n=2):
        return f'<div class="mlist" style="--n:{n}">' + ''.join(f'<div><b>{t}</b><span class="small">{d}</span></div>' for t, d in items) + '</div>'
    mods = [
        ('Content, platforms and self-understanding', 'Creator Fundamentals', ml([
            ('Content fundamentals', 'The three values of content: Inform, Relate, Entertain.'),
            ('Understand platforms', 'YouTube, Instagram, Facebook, X, LinkedIn.'),
            ('Understand creators', 'Study other content creators.'),
            ('Understand yourself', 'Analyse yourself and understand yourself.'),
            ('Start creating', 'Start creating content.')])),
        ('Script, shoot, edit, publish, promote', 'Content Creation Skills', ml([
            ('1 · Script — Writing', 'How to write a good script.'),
            ('2 · Shoot — Shooting', 'How to shoot effectively and better.'),
            ('3 · Edit — Editing', 'How to edit effectively.'),
            ('4 · Publish — Publishing', 'How to put content online.'),
            ('5 · Promote — Marketing', 'How to promote and market your content.')])),
        ('Interest, expertise and validation', 'Choosing Your Content', ml([
            ('1 · Your interest', 'Passion.'),
            ('2 · Your expertise', 'Strength.'),
            ('3 · Validate', 'Is there a need? Will people consume it? Are there others creating the same?')], 3)),
        ('Content planning and platform selection', 'Finding Your Niche', ml([
            ('What to create', 'Videos.'),
            ('How many', 'A content calendar, planned monthly, quarterly and yearly.'),
            ('Which platform', 'Instagram or YouTube. Focus on one platform.'),
            ('Analyse & improve', 'Analyse your content and improve by listening to your audience.')])),
        ('Consistency, collaboration, creativity and CTAs', 'Growth', ml([
            ('Consistency', 'Stick to the number of videos you plan. Stick to the time you publish them.'),
            ('Collaboration', 'Create content with other creators in your niche.'),
            ('Creativity', 'Present your content better. Always experiment.'),
            ('CTAs', 'Have a call to action on every piece of content.')])),
        ('Building revenue streams', 'Revenue & Monetisation',
            '<div class="big-stat"><span class="d3">10K</span><span class="small">followers: the minimum target once you build an audience</span></div>' + ml([
            ('1 · Brand deals', 'Work with brands.'),
            ('2 · Platform money', 'Earn through the platforms.'),
            ('3 · Courses & products', 'Sell your own courses and products.'),
            ('4 · Affiliate marketing', 'Earn on what you recommend.'),
            ('5 · Your services', 'Calls, consultation and workshops.'),
            ('6 · Consult for brands', 'Advise brands on content.')], 3)),
        ('How a working creator creates for a brand', 'Brand Collaboration', ml([
            ('1 · Pick a brand you like', 'Choose any brand you genuinely connect with.'),
            ('2 · Build the concept', 'Come up with the idea, script, concept and shoot plan, all in your own style.'),
            ('3 · Pitch it', 'We review your idea. Once we are confident in it, we share it with the brand.'),
            ('4 · Execute if the brand likes it', 'If the brand says yes, you make the video with them.'),
            ('5 · Use everything you learned', 'If a brand approached you tomorrow, you would know exactly how to create for it.')], 3)),
    ]
    cols = ['var(--yellow)', 'var(--blue)', 'var(--orange)', 'var(--green)', 'var(--yellow)', 'var(--blue)', 'var(--orange)']
    m = ''.join(f'<article class="module" id="module-{i+1}"><div class="k rv"><p class="eyebrow" style="--c:{cols[i]}">Module {i+1}</p><h3 class="d3">{t}</h3><p class="muted">{s}</p></div><div class="rv d1s">{body}</div></article>' for i, (s, t, body) in enumerate(mods))
    return f'''<section class="sec pad-b" id="learn" aria-labelledby="learn-h">
  <div class="railed pad-t">{head('The syllabus · 7 modules', 'What You Will Learn.', side='<p class="lead">Understand content, find your niche, grow and monetise.</p>', c='var(--blue)')}</div>
  <div class="path">{p}</div>
  <div style="height:clamp(40px,5vw,80px)"></div>
  {m}
  <div class="wrap rv" style="padding-top:clamp(20px,2vw,32px)"><a class="btn fill" href="{APPLY}">Apply for Cohort 1</a></div>
</section>'''

def s_curriculum():
    ph = [('curriculum-phase1', 'Phase 1 · Weeks 1–4', 'Creator Economy & Story Architecture', ['Audience psychology', 'Narrative architecture', 'Attention distribution', 'Week 4 guest lecture: OG Of Fashion']),
          ('curriculum-phase2', 'Phase 2 · Weeks 5–8', 'Production Craft, Sound & AI Pipelines', ['Production craft and sound', 'Ethical AI for ideation', 'Transcription indexing and editing automation, with your creative judgment in charge', 'Guest lectures: OG Of Tech (week 6), OG Of Entertainment (week 8)']),
          ('curriculum-phase3', 'Phase 3 · Weeks 9–10', 'The Studio Shoot On Ramanaidu Lot', ['Full-day production shoots on Stage 01 and Bay 04', 'Sony FX, lighting and audio provided on the lot']),
          ('curriculum-phase4', 'Phase 4 · Weeks 11–12', 'Monetization', ['Direct and indirect revenue streams', 'Build enduring media equity', 'Week 11 guest lecture: OG Of Podcast', 'Week 12 guest lecture: OG Of Lifestyle'])]
    cards = ''.join(f'''<article class="phase rv d{i}s">{cover(k, t + ' concept image', sizes='(max-width: 820px) 100vw, 25vw')}<div class="body"><span class="num muted">{w}</span><h3 class="d4">{t}</h3><ul class="small">{''.join(f"<li>{x}</li>" for x in pts)}</ul><a class="arrow-link small" href="{APPLY}">Apply now →</a></div></article>''' for i, (k, w, t, pts) in enumerate(ph))
    return f'''<section class="sec pad-b" id="curriculum" aria-labelledby="cur-h">
  <div class="railed pad-t">{head('12-week curriculum sprint', 'The 12-Week Sprint.', side='<p class="lead">Students graduate with work they made, not slides.</p>', c='var(--orange)')}</div>
  <div class="pgrid">{cards}</div>
  <p class="wrap small muted" style="padding-top:16px">Classroom images are AI-generated concepts, not photographs of the actual facilities.</p>
</section>'''

def s_program():
    pil = [('Fundamentals', 'Audience psychology, narrative architecture, and attention distribution.', ''),
           ('Ideology', 'Create with purpose. Serve a dedicated tribe over empty views and vanity metrics.', 'y'),
           ('Monetisation', 'Build enduring media equity via direct and indirect revenue streams.', '')]
    cells = ''.join(f'<div class="{c} rv d{i}s"><span class="num">{i+1}</span><span class="big" aria-hidden="true">“</span><span class="grow"></span><h3 class="d4">{t}</h3><p class="small">{p}</p></div>' for i, (t, p, c) in enumerate(pil))
    return f'''<section class="sec pad-b" id="program" aria-labelledby="pil-h">
  <div class="railed pad-t">{head('Core philosophy · 3 value pillars', 'People Pay For Value.', side='<p class="lead">Content is how you share it.</p>', c='var(--green)')}</div>
  <div class="cells" style="--n:3">{cells}</div>
</section>'''

# ---------------------------------------------------------------- creators
CREATORS = json.load(open(os.path.join(ROOT, 'src', 'creators.json')))

def s_creators():
    colors = ['c-y', 'c-b', 'c-o', 'c-g']
    out = []
    for i, c in enumerate(CREATORS):
        f = {k: (v, n) for k, v, n in c['facts']}
        subk = 'Subscribers' if 'Subscribers' in f else 'Followers'
        subs = f[subk][0]
        mk = next(k for k in f if k.startswith('Est.'))
        mv, msrc = f[mk]
        bk = 'Business' if 'Business' in f else 'Beyond'
        bv = f[bk][0]
        started = f['Started'][0]
        if mv == 'Not public':
            money = f'<div class="st money np"><span class="lbl">{mk}</span><span class="big sm">Not public</span></div>'
        else:
            per = 'year' in mv
            amt = mv.replace(' crore', ' Cr').replace(' in a year', '').replace(' a year', '')
            money = (f'<div class="st money"><span class="lbl">{mk}</span><span class="big">{e(amt)}'
                     + ('<small> /yr</small>' if per else '') + f'</span><span class="src">{e(msrc)}</span></div>')
        out.append(f'''<article class="cr rv" data-group="{c['group']}">
      <div class="top"><span class="ini {colors[i%4]}" aria-hidden="true">{c['ini']}</span><div style="display:grid;gap:2px"><span class="cat">{e(c['cat'])} · since {e(started)}</span><h3 class="d4">{e(c['name'])}</h3><span class="small muted">{e(c['handle'])}</span></div></div>
      <div class="stats"><div class="st"><span class="lbl">{subk}</span><span class="big">{e(subs)}</span></div>{money}</div>
      <div class="biz"><span class="lbl">{bk}</span><b>{e(bv)}</b></div>
      <p class="story">{e(c['story'])}</p></article>''')
    return f'''<section class="sec pad-b" id="creators" aria-labelledby="made-h">
  <div class="railed pad-t">{head('They started at zero', 'Learn From Their Journeys.', side='<p class="lead">Telugu, Hindi and international creators who turned a channel into a career, and often a company.</p>', c='var(--yellow)')}</div>
  <div class="tabs" role="tablist" data-tabs="cgrid"><button role="tab" aria-selected="true" data-group="all">All</button><button role="tab" aria-selected="false" data-group="telugu">Telugu creators</button><button role="tab" aria-selected="false" data-group="hindi">Hindi creators</button><button role="tab" aria-selected="false" data-group="intl">International</button></div>
  <div class="cgrid" id="cgrid">{''.join(out)}</div>
  <p class="wrap small muted" style="padding-top:18px;max-width:70em">Subscriber counts are approximate, as of late 2026. Earnings are third-party estimates, not figures the creators have shared, and are labelled with their source: Forbes Top Creators 2025, exchange4media (2025 media estimates of net worth), Celebrity Net Worth, and NetWorthSpot models of YouTube ad revenue. “Not public” means no reliable estimate was found.</p>
</section>'''

# ---------------------------------------------------------------- apply page
CREATOR_TYPES = ['Fashion & Beauty', 'Tech', 'Entertainment & Comedy', 'Podcast', 'Lifestyle & Vlogs', 'Education & Teaching', 'Food & Cooking', 'Finance & Business', 'Other']

def s_apply_page():
    cells = ''.join(f'<div class="{c}"><div class="top"><span class="big">{b}</span>{ico(ic)}</div><span class="grow"></span><h3 class="d4">{t}</h3><p class="small">{d}</p></div>' for c, b, ic, t, d in [
        ('y', '12', 'calendar', 'Weeks', 'Classes on Sundays. Publish in between, around your work.'),
        ('', '7', 'book', 'Modules', 'From finding your niche to growth, monetisation and brand work.'),
        ('b', '5', 'mic', 'Guest lectures', 'Two-hour Sunday sessions with working creators.'),
        ('', '2', 'video', 'Weeks of shoots', 'Full-day production on Stage 01 and Bay 04, with gear provided.')])
    facts = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in [
        ('Who it is for', 'Anyone, in any domain, alongside their job. No followers needed, and a smartphone is enough to start.'),
        ('Mentors', 'D. Suresh Babu and Rana Daggubati.'),
        ('Where', 'Ramanaidu Studios, Jubilee Hills, Hyderabad.'),
        ('Begins', 'February 2027.'),
        ('Apply by', '31 January 2027.'),
        ('Cost', 'Applying is free. Tuition is paid only after formal selection.'),
        ('After you apply', 'We review your application and email you about the next steps.')])
    opts = ''.join(f'<option>{e(t)}</option>' for t in CREATOR_TYPES)
    return f'''<div class="ap" id="ap">
<section class="ap-sum" id="summary" aria-labelledby="ap-h">
  <div class="wrap ap-head">
    <p class="eyebrow" style="--c:var(--yellow)">Cohort 1 · Begins February 2027</p>
    <h1 class="d2" id="ap-h">Your 12 Weeks At <span class="tx-g">Ramanaidu Studios</span>.</h1>
    <p class="lead">Here is the cohort in short. When you are ready, begin your application.</p>
    <div class="btns"><a class="btn fill" href="#form" data-begin>Begin application</a><a class="btn" href="/syllabus">See the syllabus</a></div>
    <p class="small muted">Free to apply. Five short questions.</p>
  </div>
  <div class="cells two-sm" style="--n:4">{cells}</div>
  <dl class="wrap ap-facts">{facts}</dl>
  <div class="wrap btns ap-end"><a class="btn fill" href="#form" data-begin>Begin application</a></div>
</section>
<section class="ap-form wrap" id="form" aria-labelledby="am-h">
  <div class="ap-card">
    <div class="ap-fill">
      <a class="small ml" href="#summary" data-back>← Back to the summary</a>
      <h2 class="d3" id="am-h" tabindex="-1">Apply for Cohort 1.</h2>
      <p class="small muted">Free to apply. Applications close 31 Jan 2027.</p>
      <form class="am-form" novalidate>
        <label><span>Full name *</span><input name="name" autocomplete="name" required maxlength="120"></label>
        <label><span>Email *</span><input name="email" type="email" autocomplete="email" required maxlength="200"></label>
        <label><span>What kind of creator do you want to become? *</span><select name="type" required><option value="" selected disabled>Choose one</option>{opts}</select></label>
        <label class="am-other" hidden><span>Tell us your niche *</span><input name="other" maxlength="60"></label>
        <label><span>Instagram or YouTube link <em>(if you have one)</em></span><input name="link" type="url" inputmode="url" placeholder="https://instagram.com/yourhandle" maxlength="300"></label>
        <label><span>What challenges do you face in content creation? *</span><textarea name="challenges" rows="4" required maxlength="3000"></textarea></label>
        <label class="am-hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
        <p class="small muted">By applying, you agree to our <a class="ml" href="/terms" target="_blank" rel="noopener">Terms &amp; Conditions</a> and <a class="ml" href="/privacy" target="_blank" rel="noopener">Privacy Policy</a>. Content created or shot within the cohort is owned by us and may be used for marketing.</p>
        <p class="am-err small" role="alert" hidden></p>
        <button class="btn fill am-send" type="submit">Submit application</button>
      </form>
    </div>
    <div class="am-done" hidden><h2 class="d3" tabindex="-1">Thank you.</h2><p class="lead">Your application is in. We will email you about the next steps for Cohort 1. Questions? Write to {MAIL}.</p><a class="btn" href="/">Back to home</a></div>
  </div>
</section>
</div>'''

# ---------------------------------------------------------------- legal
def s_legal(sections):
    toc = ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t, _ in sections)
    block = lambda b: f'<p>{b}</p>' if isinstance(b, str) else '<ul>' + ''.join(f'<li>{x}</li>' for x in b) + '</ul>'
    body = ''.join(f'<section class="lg-s" id="{i}" aria-labelledby="{i}-h"><h2 class="d4" id="{i}-h"><span class="num">{n}</span>{t}</h2><div class="lg-b">{"".join(map(block, bs))}</div></section>'
                   for n, (i, t, bs) in enumerate(sections, 1))
    return f'''<div class="legal wrap pad-b"><nav class="lg-toc" aria-label="On this page"><p class="eyebrow" style="--c:var(--yellow)">On this page</p><ol>{toc}</ol></nav><div>{body}</div></div>'''

# ---------------------------------------------------------------- pages
def build():
    pages = {
        'index.html': page('/', 'Creators’ Studio by Ramanaidu, Hyderabad',
            'Creators’ Studio by Ramanaidu: a 12-week creator program inside Ramanaidu Studios, Hyderabad. Cohort 1 begins February 2027.',
            '\n'.join([s_hero(), s_why_exists(), s_why(), s_orange(), s_legacy(), s_mentors(), s_masterclasses(), s_brands(), s_advantages(),
                       s_whofor(), s_join(), s_apply(), s_faq(), FINAL()])),
        'why-us.html': page('/why-us', 'Why Ramanaidu Studios | Creators’ Studio by Ramanaidu',
            'Why Ramanaidu Studios started Creators’ Studio: 60 years in films, then a film school, now a creator incubator.',
            '\n'.join([phero('Why Ramanaidu Studios', 'Why Ramanaidu Studios.', 'Sixty years of films, a film school on a working lot, and now a school for content creators.', 'suresh', 'D. Suresh Babu', pos='50% 20%'),
                       s_why_exists('suresh'), s_legacy(), s_advantages(), FINAL()]), og='suresh'),
        'why-create.html': page('/why-create', 'Why become a creator | Creators’ Studio by Ramanaidu',
            'Why become a content creator, how to join Cohort 1, and how the orange economy will shape India.',
            '\n'.join([phero('Why create', 'Creators Are The New Superstars.', 'Fame on your own terms, income from brands, and a voice that is heard. Here is why, and how to start.', 'podcast', 'A creator recording a podcast'),
                       s_why(), s_join(), s_orange(), FINAL()]), og='podcast'),
        'syllabus.html': page('/syllabus', 'Syllabus | Creators’ Studio by Ramanaidu',
            'Seven modules and a 12-week sprint: content fundamentals, creation skills, niche, growth, monetisation and brand collaboration, with shoots on the Ramanaidu lot.',
            '\n'.join([phero('Syllabus', 'The Syllabus.', 'Seven modules, a 12-week sprint and three value pillars. Learn, understand, create, grow and monetise.', 'curriculum-phase3', 'A Creators’ Studio classroom concept'),
                       s_learn(), s_curriculum(), s_program(), FINAL()]), og='curriculum-phase3'),
        'creators.html': page('/creators', 'Creators who made it big | Creators’ Studio by Ramanaidu',
            'Telugu, Hindi and international creators who started at zero: their start, audience, earnings estimates and businesses.',
            '\n'.join([phero('Creators', 'Creators Who Made It Big.', 'Thirteen creators who started at zero. Learn from their journeys.', 'creator-room', 'A creator at a desk with a cinema camera'),
                       s_creators(), FINAL()]), og='creator-room'),
        'mentors.html': page('/mentors', 'Mentors and the lot | Creators’ Studio by Ramanaidu',
            'Mentors D. Suresh Babu and Rana Daggubati, working-creator masterclasses, and full-day shoots on the Ramanaidu lot.',
            '\n'.join([phero('Mentors', 'Mentors & The Lot.', 'Direct mentorship, working-creator masterclasses and full-day shoots on a real studio lot.', 'rana', 'Rana Daggubati', pos='50% 22%'),
                       s_mentors(), s_masterclasses(), FINAL()]), og='rana'),
        'admissions.html': page('/admissions', 'Admissions | Creators’ Studio by Ramanaidu',
            'Who Creators’ Studio is for, Cohort 1 key dates, and how admissions and tuition work: apply free, pay only if selected.',
            '\n'.join([phero('Admissions', 'Admissions.', 'Apply free by 31 January 2027. Tuition is paid only after formal selection.', 'editing', 'Creators editing together'),
                       s_whofor(), s_admissions(), s_apply(), FINAL()]), og='editing'),
        'who-is-this-for.html': page('/who-is-this-for', 'Who Is This For | Creators’ Studio by Ramanaidu',
            'Who Creators’ Studio is for: anyone who wants to become a creator in any domain while keeping their job. Working professionals, teachers, makers and business owners.',
            '\n'.join([phero('Who it is for', 'Who We’re Looking For.', 'Anyone, in any domain, alongside their job. Software engineer, marketer, teacher, tailor, business owner: if you want to become a creator, this is for you.', 'creator-room', 'A creator at a desk with a camera', cells=((1,1,'g'),(0,3,'y'),(2,4,'o'))),
                       s_whofor_full(), s_apply(), FINAL()]), og='creator-room'),
        'faqs.html': page('/faqs', 'FAQs | Creators’ Studio by Ramanaidu',
            'Answers to common questions about Creators’ Studio by Ramanaidu: equipment, shoots, AI and payment.',
            '\n'.join([phero('FAQs', FAQ_TITLE, 'Answers to the questions applicants ask us most.', 'phase2', 'A Creators’ Studio session', cells=((2,1,'b'),(0,2,'y'))),
                       s_faq(h=False), FINAL()]), og='phase2'),
        'apply.html': page('/apply', 'Apply for Cohort 1 | Creators’ Studio by Ramanaidu',
            'The Creators’ Studio cohort in short, and the application: 12 weeks at Ramanaidu Studios, Hyderabad. Free to apply by 31 January 2027.',
            s_apply_page(), og='editing'),
        'privacy.html': page('/privacy', 'Privacy Policy | Creators’ Studio by Ramanaidu',
            'What personal data Creators’ Studio by Ramanaidu collects, how we use it, and your rights.',
            '\n'.join([phero('Privacy Policy', 'Privacy Policy.', f'What we collect, why we collect it, and your choices. Last updated {UPDATED}.', 'campus-front', 'Ramanaidu Studios campus', cells=((1,1,'g'),(0,3,'y'))),
                       s_legal(PRIVACY)])),
        'terms.html': page('/terms', 'Terms & Conditions | Creators’ Studio by Ramanaidu',
            'Terms for applying to and joining Creators’ Studio by Ramanaidu: content ownership, marketing consent, education materials, tuition and conduct.',
            '\n'.join([phero('Terms &amp; Conditions', 'Terms &amp; Conditions.', f'The rules for using this site, applying and joining the cohort. Last updated {UPDATED}.', 'studio-space', 'A student crew shooting on the lot', cells=((1,1,'b'),(0,3,'o'))),
                       s_legal(TERMS)]), og='studio-space'),
    }
    for name, html in pages.items():
        open(os.path.join(ROOT, name), 'w', encoding='utf-8').write(html)
    print('built', len(pages), 'pages')

if __name__ == '__main__':
    build()
