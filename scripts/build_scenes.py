"""Builds the six Services motion graphics (inline SVG) and their stylesheet.
Each scene is a small piece of production software, animated on one 8-second loop.
Writes: scenes.json (id -> svg markup) and motion-scenes.css."""
import json, math, random, sys

random.seed(7)
OUT_CSS = sys.argv[1]
OUT_SVG = sys.argv[2]

def chrome(title, right=''):
    return (f'<g class="ms-chrome"><circle cx="22" cy="15" r="2.6"/><circle cx="31" cy="15" r="2.6"/><circle cx="40" cy="15" r="2.6"/>'
            f'<text x="52" y="18">{title}</text>' + (f'<text x="378" y="18" text-anchor="end">{right}</text>' if right else '') + '</g>')

def svg(cls, label, body, defs=''):
    return (f'<svg class="mg mg2 {cls}" viewBox="0 0 400 260" preserveAspectRatio="xMidYMid meet" role="img" aria-label="{label}">'
            f'<defs>{defs}</defs>{body}</svg>')

scenes = {}

# ---------------------------------------------------------------- 1. edit
def wave(x0, x1, y, h, step, cls_prefix):
    out = []
    for i, x in enumerate(range(x0, x1, step)):
        a = h * (0.25 + 0.75 * abs(math.sin(i * 0.55) * math.cos(i * 0.21)))
        out.append(f'<rect class="{cls_prefix}{i % 4}" x="{x}" y="{y - a / 2:.1f}" width="2.4" height="{a:.1f}" rx="1.2"/>')
    return ''.join(out)

ed_defs = ('<clipPath id="ed-mon"><rect x="22" y="28" width="170" height="96" rx="6"/></clipPath>'
           '<linearGradient id="ed-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6b3fa0"/><stop offset=".7" stop-color="#f08a5d"/><stop offset="1" stop-color="#ffcf8a"/></linearGradient>'
           '<linearGradient id="ed-teal" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0f5960"/><stop offset="1" stop-color="#0b1c25"/></linearGradient>'
           '<radialGradient id="ed-wheel"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>')
windows = ''.join(f'<rect class="ed-win" x="{x}" y="{y}" width="3" height="4"/>' for x in range(58, 178, 11) for y in range(70, 116, 9) if random.random() > .35)
ed = chrome('Sequence 01 — Timeline', '25 fps') + (
    '<g clip-path="url(#ed-mon)">'
    '<g class="ed-shot ed-s1"><rect x="22" y="28" width="170" height="96" fill="url(#ed-sky)"/><circle cx="74" cy="86" r="15" fill="#ffe2b0"/>'
    '<path d="M22 124L62 92L84 106L118 78L150 102L172 90L192 104V124Z" fill="#1d1430"/><path d="M22 124L48 110L90 118L130 104L192 118V124Z" fill="#120c1f"/></g>'
    '<g class="ed-shot ed-s2"><rect x="22" y="28" width="170" height="96" fill="#101a2c"/>'
    '<path d="M22 124V96h14V78h18v20h12V64h22v34h10V84h20V70h16v28h14V88h22v36Z" fill="#0a1120"/>' + windows + '</g>'
    '<g class="ed-shot ed-s3"><rect x="22" y="28" width="170" height="96" fill="url(#ed-teal)"/><circle cx="107" cy="70" r="17" fill="#081217"/>'
    '<path d="M70 124c4-26 20-36 37-36s33 10 37 36Z" fill="#081217"/><path d="M90 66c4-9 22-11 30-2" stroke="#7fe3ec" stroke-width="2" fill="none" opacity=".6"/></g>'
    '</g>'
    '<rect class="ms-frame" x="22" y="28" width="170" height="96" rx="6"/>'
    '<text class="ms-tag" x="30" y="40">PGM</text><rect class="ed-prog" x="22" y="121" width="170" height="3"/>'
    # inspector
    '<rect class="ms-panel" x="204" y="28" width="174" height="96" rx="6"/><text class="ms-label" x="214" y="42">Colour</text>'
    '<circle class="ed-wheelring" cx="238" cy="86" r="24"/><circle cx="238" cy="86" r="22" fill="url(#ed-wheel)" opacity=".18"/>'
    '<circle class="ed-dot" r="3.4"><animateMotion dur="8s" repeatCount="indefinite" path="M238 86m-8 0a8 6 0 1 0 16 0a8 6 0 1 0 -16 0"/></circle>'
    + ''.join(f'<text class="ms-label" x="274" y="{y + 3}">{t}</text><rect class="ed-track" x="298" y="{y}" width="70" height="2" rx="1"/>'
              f'<circle class="ed-knob ed-k{i}" cx="{316 + i * 9}" cy="{y + 1}" r="4.2"/>' for i, (t, y) in enumerate([('Exp', 62), ('Con', 84), ('Sat', 106)]))
    +
    # timeline
    '<path class="ms-ruler" d="' + ''.join(f'M{x} 136v{5 if (x - 52) % 54 else 9}' for x in range(52, 377, 9)) + '"/>'
    + ''.join(f'<text class="ms-label" x="24" y="{y}">{t}</text>' for t, y in [('V2', 154), ('V1', 175), ('A1', 199), ('A2', 223)]) +
    '<rect class="ms-lane" x="50" y="145" width="328" height="14" rx="3"/><rect class="ms-lane" x="50" y="165" width="328" height="16" rx="3"/>'
    '<rect class="ms-lane" x="50" y="188" width="328" height="18" rx="3"/><rect class="ms-lane" x="50" y="212" width="328" height="18" rx="3"/>'
    '<g class="ed-title"><rect x="188" y="146" width="66" height="12" rx="3"/><text x="194" y="155">Title</text></g>'
    '<rect class="ed-c1" x="52" y="166" width="106" height="14" rx="3"/><rect class="ed-c2" x="161" y="166" width="104" height="14" rx="3"/>'
    '<rect class="ed-c3" x="268" y="166" width="108" height="14" rx="3"/><rect class="ed-gap" x="321" y="165" width="2.4" height="16"/>'
    '<g class="ed-wa">' + wave(54, 374, 197, 14, 5, 'ed-b') + '</g>'
    '<g class="ed-wb">' + wave(54, 374, 221, 11, 5, 'ed-b') + '</g>'
    '<path class="ed-razor" d="M322 140V186"/>'
    '<g class="ed-play"><path class="ms-playline" d="M52 132V234"/><path class="ms-playhead" d="M46 128h12v5l-6 6l-6-6z"/></g>'
)
scenes['edit'] = svg('ms-edit', 'An edit timeline playing: shots cut on the monitor as the playhead crosses each cut, a title drops in, a razor splits a clip and the colour controls move', ed, ed_defs)

# ---------------------------------------------------------------- 2. shoot
sh_defs = ('<linearGradient id="sh-bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#16343a"/><stop offset=".55" stop-color="#0e1a20"/><stop offset="1" stop-color="#2a1a12"/></linearGradient>'
           '<filter id="sh-bokeh" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.2"/></filter>'
           '<filter id="sh-focus" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="6"><animate attributeName="stdDeviation" dur="8s" repeatCount="indefinite" values="6;6;0;0;6" keyTimes="0;.2;.34;.86;1"/></feGaussianBlur></filter>'
           '<radialGradient id="sh-rim" cx=".7" cy=".3"><stop offset="0" stop-color="#ffc98f" stop-opacity=".55"/><stop offset="1" stop-color="#ffc98f" stop-opacity="0"/></radialGradient>')
bokeh = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity="{o}"/>' for x, y, r, c, o in [
    (60, 70, 16, '#6cd8b0', .35), (110, 50, 9, '#ffc98f', .45), (300, 60, 20, '#6cd8b0', .25), (350, 110, 12, '#ffc98f', .4),
    (40, 170, 11, '#ffc98f', .3), (330, 190, 18, '#6cd8b0', .25), (260, 40, 7, '#fff', .35), (150, 210, 8, '#ffc98f', .3)])
sh = (
    '<rect x="0" y="0" width="400" height="260" fill="url(#sh-bg)"/>'
    '<g class="sh-bokeh" filter="url(#sh-bokeh)">' + bokeh + '</g>'
    '<g filter="url(#sh-focus)"><circle cx="200" cy="112" r="34" fill="url(#sh-rim)"/><circle cx="200" cy="114" r="27" fill="#0a1114"/>'
    '<path d="M134 262c6-54 34-78 66-78s60 24 66 78Z" fill="#0a1114"/><path d="M214 92c10 4 16 14 15 26" stroke="#ffc98f" stroke-width="2.4" fill="none" opacity=".75"/>'
    '<path d="M238 200c14 10 22 30 24 60" stroke="#ffc98f" stroke-width="2" fill="none" opacity=".5"/></g>'
    '<path class="sh-thirds" d="M133 28V246M267 28V246M14 98H386M14 174H386"/>'
    '<path class="sh-corners" d="M20 34v-10h14M366 24h14v10M380 228v10h-14M34 238H20v-10"/>'
    '<g class="sh-box"><path d="M168 82h10M168 82v10M232 82h-10M232 82v10M168 146h10M168 146v-10M232 146h-10M232 146v-10"/></g>'
    '<text class="sh-lock" x="200" y="160" text-anchor="middle">FOCUS LOCK</text>'
    '<g class="sh-hud"><circle class="sh-rec" cx="30" cy="44" r="4"/><text x="40" y="47">REC  00:12:04:18</text>'
    '<text x="372" y="47" text-anchor="end">4K · 25p</text><rect x="340" y="54" width="22" height="9" rx="2" class="sh-bat"/><rect x="342" y="56" width="14" height="5" rx="1" class="sh-batfill"/>'
    '<text x="200" y="230" text-anchor="middle">ISO 800    1/50    f/2.8    5600K</text></g>'
    '<path class="sh-scale" d="' + ''.join(f'M{x} 242v{4 if x % 20 else 7}' for x in range(150, 251, 10)) + '"/>'
    '<path class="sh-needle" d="M200 238l-4-6h8z"/>'
    '<g class="sh-meter"><rect class="sh-m1" x="26" y="196" width="4" height="40" rx="1"/><rect class="sh-m2" x="33" y="196" width="4" height="40" rx="1"/></g>'
)
scenes['shoot'] = svg('ms-shoot', 'A camera viewfinder pulling focus onto a subject: the focus box locks, recording blinks and exposure settles', sh, sh_defs)

# ---------------------------------------------------------------- 3. motion
path = 'M64 122C116 34 236 156 330 52'
mo_defs = ('<linearGradient id="mo-curve" x1="0" x2="1"><stop offset="0" stop-color="var(--ui-secondary)"/><stop offset="1" stop-color="var(--ui-accent)"/></linearGradient>'
           '<linearGradient id="mo-fill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a99bff" stop-opacity=".35"/><stop offset="1" stop-color="#a99bff" stop-opacity="0"/></linearGradient>'
           '<filter id="mo-glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>')
def mover(delay, opacity, cls):
    return (f'<g class="{cls}" opacity="{opacity}"><rect x="-13" y="-13" width="26" height="26" rx="7"/><circle r="5" class="mo-core"/>'
            f'<animateMotion dur="8s" begin="{delay}s" repeatCount="indefinite" path="{path}" keyPoints="0;1;1;0;0" keyTimes="0;.42;.52;.94;1" calcMode="spline" '
            'keySplines=".6 0 .2 1;0 0 1 1;.6 0 .2 1;0 0 1 1"/></g>')
dots = ''.join(f'<circle cx="{x}" cy="{y}" r=".9"/>' for x in range(24, 380, 16) for y in range(32, 146, 16))
mo = chrome('Comp 01 — Graph editor', 'Position') + (
    '<g class="mo-grid">' + dots + '</g>'
    f'<path class="mo-path" d="{path}"/><path class="mo-key" d="M64 115l7 7-7 7-7-7z"/><path class="mo-key" d="M330 45l7 7-7 7-7-7z"/>'
    + mover(-0.36, .12, 'mo-ghost') + mover(-0.24, .22, 'mo-ghost') + mover(-0.12, .4, 'mo-ghost') +
    '<g filter="url(#mo-glow)">' + mover(0, 1, 'mo-obj') + '</g>'
    '<rect class="ms-panel" x="20" y="156" width="360" height="86" rx="6"/>'
    '<path class="mo-axis" d="M40 230H362M40 166V230"/>'
    '<path class="mo-area" d="M40 230C104 230 128 176 200 176C272 176 296 230 360 230Z" fill="url(#mo-fill)"/>'
    '<path class="mo-speed" stroke="url(#mo-curve)" d="M40 230C104 230 128 176 200 176C272 176 296 230 360 230">'
    '<animate attributeName="d" dur="8s" repeatCount="indefinite" calcMode="spline" keySplines=".5 0 .5 1;.5 0 .5 1" keyTimes="0;.5;1" '
    'values="M40 230C104 230 128 176 200 176C272 176 296 230 360 230;M40 230C140 230 150 170 200 170C250 170 260 230 360 230;M40 230C104 230 128 176 200 176C272 176 296 230 360 230"/></path>'
    '<g class="mo-handles"><path d="M40 230H104M360 230H296"/><circle cx="104" cy="230" r="3.2"><animate attributeName="cx" dur="8s" repeatCount="indefinite" values="104;140;104" calcMode="spline" keySplines=".5 0 .5 1;.5 0 .5 1" keyTimes="0;.5;1"/></circle>'
    '<circle cx="296" cy="230" r="3.2"><animate attributeName="cx" dur="8s" repeatCount="indefinite" values="296;260;296" calcMode="spline" keySplines=".5 0 .5 1;.5 0 .5 1" keyTimes="0;.5;1"/></circle></g>'
    '<text class="ms-label" x="44" y="176">Speed</text><text class="ms-label" x="356" y="176" text-anchor="end">px/s</text>'
    '<g class="mo-play"><path class="ms-playline" d="M40 160V238"/></g>'
)
scenes['motion'] = svg('ms-motion', 'A motion graphics graph editor: a shape eases along a motion path with a trail while its speed curve is adjusted', mo, mo_defs)

# ---------------------------------------------------------------- 4. social
def reel(y, kind):
    base = f'<g transform="translate(0 {y})">'
    if kind == 0:
        body = ('<rect x="156" y="26" width="88" height="206" fill="url(#so-g1)"/><circle cx="200" cy="112" r="20" fill="#2a1410"/>'
                '<path d="M164 232c4-44 18-64 36-64s32 20 36 64Z" fill="#2a1410"/>')
    elif kind == 1:
        body = ('<rect x="156" y="26" width="88" height="206" fill="url(#so-g2)"/><circle cx="214" cy="80" r="12" fill="#ffe3a8" opacity=".9"/>'
                '<path d="M156 232v-58h12v-24h14v34h10v-46h18v40h10v-20h14v74Z" fill="#170c22"/>')
    else:
        body = ('<rect x="156" y="26" width="88" height="206" fill="url(#so-g3)"/><rect x="168" y="92" width="64" height="12" rx="2" fill="#fff" opacity=".92"/>'
                '<rect x="168" y="110" width="44" height="12" rx="2" fill="#ffb36b"/><rect x="168" y="128" width="56" height="12" rx="2" fill="#fff" opacity=".92"/>')
    cap = ('<circle cx="168" cy="198" r="6" fill="#ffffff55"/><rect x="178" y="194" width="34" height="4" rx="2" fill="#ffffffcc"/>'
           '<rect x="164" y="208" width="58" height="3" rx="1.5" fill="#ffffff80"/><rect x="164" y="215" width="44" height="3" rx="1.5" fill="#ffffff60"/>')
    return base + body + cap + '</g>'
so_defs = ('<clipPath id="so-screen"><rect x="156" y="26" width="88" height="206" rx="12"/></clipPath>'
           '<linearGradient id="so-g1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f2a65a"/><stop offset="1" stop-color="#7a2f3b"/></linearGradient>'
           '<linearGradient id="so-g2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5b3ea8"/><stop offset="1" stop-color="#e0786a"/></linearGradient>'
           '<linearGradient id="so-g3" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1d2b4f"/><stop offset="1" stop-color="#0d1426"/></linearGradient>')
heart = 'M0 3.5C-1.6 0.4-6 0.9-6 4.6C-6 7.6-2.4 9.8 0 12C2.4 9.8 6 7.6 6 4.6C6 0.9 1.6 0.4 0 3.5Z'
so = (
    '<g class="so-stats"><rect class="ms-panel" x="20" y="56" width="118" height="82" rx="8"/><text class="ms-label" x="32" y="76">Views</text>'
    '<text class="so-big" x="32" y="100">12.4K</text><polyline class="so-spark" points="32,126 46,122 58,124 72,114 86,116 100,104 112,106 126,92"/>'
    '<g class="so-chip"><rect x="74" y="64" width="56" height="16" rx="8"/><text x="102" y="75" text-anchor="middle">+1,240</text></g></g>'
    '<rect class="so-phone" x="150" y="18" width="100" height="222" rx="18"/>'
    '<g clip-path="url(#so-screen)"><g class="so-feed">' + reel(0, 0) + reel(206, 1) + reel(412, 2) + reel(618, 0) + '</g>'
    '<rect class="so-progress-bg" x="162" y="32" width="76" height="2.4" rx="1.2"/><rect class="so-progress" x="162" y="32" width="76" height="2.4" rx="1.2"/></g>'
    '<rect class="so-notch" x="186" y="22" width="28" height="5" rx="2.5"/>'
    f'<g class="so-actions"><g transform="translate(232 150)"><path class="so-heart" d="{heart}"/></g>'
    '<circle cx="232" cy="178" r="5" class="so-icon"/><path class="so-icon" d="M227 196l10-4-4 10-1.5-4.5z"/></g>'
    + ''.join(f'<g transform="translate({226 + i * 6} 150)"><g class="so-float so-f{i}"><path d="{heart}" transform="scale(.7)"/></g></g>' for i in range(3)) +
    '<g class="so-formats">' + ''.join(f'<g class="so-fmt so-fmt{i}"><rect x="276" y="{70 + i * 30}" width="86" height="22" rx="11"/><text x="319" y="{85 + i * 30}" text-anchor="middle">{t}</text></g>'
                                       for i, t in enumerate(['9:16 Reel', '1:1 Post', '16:9 YouTube'])) + '</g>'
    '<g class="so-toast"><rect x="262" y="190" width="116" height="26" rx="8"/><circle cx="276" cy="203" r="4.5"/><text x="286" y="207">Posted · 3 formats</text></g>'
)
scenes['social'] = svg('ms-social', 'A phone feed of reels swiping up, likes popping, views climbing and the same video exported in three formats', so, so_defs)

# ---------------------------------------------------------------- 5. podcast
def shot(kind, x, y, w, h, cls):
    s = w / 224
    g = f'<g class="{cls}" transform="translate({x} {y}) scale({s:.4f})">'
    bg = '<rect width="224" height="124" fill="#162019"/><rect y="88" width="224" height="36" fill="#0f1611"/><rect x="150" y="16" width="56" height="40" rx="3" fill="#24331f"/>'
    person = lambda px, c: (f'<circle cx="{px}" cy="62" r="17" fill="{c}"/><path d="M{px - 34} 124c4-30 16-44 34-44s30 14 34 44Z" fill="{c}"/>')
    mic = lambda mx: f'<path d="M{mx} 70v26M{mx - 8} 96h16" stroke="#8fd46b" stroke-width="2.4"/><rect x="{mx - 5}" y="56" width="10" height="16" rx="5" fill="#8fd46b"/>'
    if kind == 'host':
        body = person(84, '#0a0f0b') + mic(126)
    elif kind == 'guest':
        body = person(140, '#0a0f0b') + mic(98)
    else:
        body = ('<g transform="translate(0 10) scale(.8)">' + person(70, '#0a0f0b') + person(210, '#0a0f0b') + '</g>'
                '<rect x="60" y="100" width="104" height="8" rx="2" fill="#2d3b26"/>' + mic(92) + mic(132))
    return g + bg + body + '</g>'
po_defs = '<clipPath id="po-pgm"><rect x="20" y="30" width="224" height="124" rx="6"/></clipPath>'
tiles = ''
for i, (k, t) in enumerate([('host', 'CAM 1 · Host'), ('guest', 'CAM 2 · Guest'), ('wide', 'CAM 3 · Wide')]):
    y = 30 + i * 43
    tiles += (f'<g class="po-tile po-t{i}"><clipPath id="po-c{i}"><rect x="256" y="{y}" width="122" height="38" rx="4"/></clipPath>'
              f'<g clip-path="url(#po-c{i})">' + shot(k, 256, y - 14, 122, 66, '') + '</g>'
              f'<rect class="po-tileframe" x="256" y="{y}" width="122" height="38" rx="4"/><text class="po-tilelabel" x="262" y="{y + 33}">{t}</text></g>')
def bars(y, cls):
    out = []
    for i, x in enumerate(range(70, 330, 5)):
        a = 4 + 14 * abs(math.sin(i * 0.7 + (0 if cls == 'a' else 1.3)) * math.sin(i * 0.23))
        out.append(f'<rect class="po-b{i % 5}" x="{x}" y="{y - a / 2:.1f}" width="2.6" height="{a:.1f}" rx="1.3"/>')
    return f'<g class="po-wave po-w{cls}">' + ''.join(out) + '</g>'
po = (
    '<g clip-path="url(#po-pgm)">' + shot('host', 20, 30, 224, 124, 'po-pg po-p0') + shot('guest', 20, 30, 224, 124, 'po-pg po-p1') + shot('wide', 20, 30, 224, 124, 'po-pg po-p2') + '</g>'
    '<rect class="ms-frame" x="20" y="30" width="224" height="124" rx="6"/>'
    '<g class="po-live"><rect x="28" y="38" width="38" height="14" rx="7"/><circle cx="36" cy="45" r="2.6"/><text x="42" y="48.5">LIVE</text></g>'
    '<text class="ms-tag" x="236" y="148" text-anchor="end">PGM</text>'
    + tiles +
    '<rect class="ms-panel" x="20" y="164" width="358" height="78" rx="6"/>'
    '<text class="ms-label" x="30" y="190">Host</text><text class="ms-label" x="30" y="224">Guest</text>'
    + bars(186, 'a') + bars(220, 'b') +
    '<g class="po-meters">' + ''.join(f'<rect class="po-mbg" x="{344 + i * 12}" y="174" width="7" height="60" rx="2"/><rect class="po-m po-m{i}" x="{344 + i * 12}" y="174" width="7" height="60" rx="2"/>' for i in range(2)) + '</g>'
)
scenes['podcast'] = svg('ms-podcast', 'A live podcast switcher cutting between host, guest and wide cameras while two voice channels and their levels move', po, po_defs)

# ---------------------------------------------------------------- 6. story
panels = [
    'M8 40H70M8 40C22 34 30 26 40 30C50 34 56 26 70 28M50 14a6 6 0 1 0 0.1 0',                       # landscape with sun
    'M39 50V36M30 50c2-10 6-14 9-14s7 4 9 14M39 22a7 7 0 1 0 0.1 0M8 50H70',                            # person mid shot
    'M12 30C24 16 54 16 66 30C54 44 24 44 12 30ZM39 30a7 7 0 1 0 0.1 0',                                 # eye close-up
    'M18 22H60M24 32H54M30 42H48',                                                                       # title card
]
st = chrome('Storyboard — Scene 01', '4 shots')
for i, d in enumerate(panels):
    x = 22 + i * 92
    st += (f'<g class="st-panel st-p{i}"><rect class="st-card" x="{x}" y="30" width="78" height="56" rx="5"/>'
           f'<path class="st-sketch" d="{d}" transform="translate({x} 30)" pathLength="1"/>'
           f'<text class="ms-label" x="{x}" y="99">{["Wide", "Medium", "Close-up", "Title"][i]}</text><text class="ms-label st-num" x="{x + 78}" y="99" text-anchor="end">0{i + 1}</text></g>')
    if i < 3:
        st += f'<path class="st-arrow st-a{i}" d="M{x + 81} 58h8m-3-3 3 3-3 3" pathLength="1"/>'
st += ('<text class="st-slug" x="22" y="122">INT. STUDIO — DAY</text>'
       '<rect class="st-line st-l0" x="22" y="130" width="210" height="4" rx="2"/><rect class="st-line st-l1" x="22" y="139" width="164" height="4" rx="2"/>'
       '<rect class="st-line st-l2" x="22" y="148" width="188" height="4" rx="2"/>'
       '<g class="st-note"><rect x="258" y="114" width="120" height="40" rx="6"/><text x="268" y="130">Beat: the reveal</text><text x="268" y="144">Hold 2s on the eyes</text></g>')
arc = 'M24 236C100 234 150 214 206 194C250 178 284 160 306 172C330 184 350 214 376 222'
st_defs = ('<linearGradient id="st-fill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fe870" stop-opacity=".28"/><stop offset="1" stop-color="#9fe870" stop-opacity="0"/></linearGradient>'
           '<clipPath id="st-reveal"><rect class="st-revealrect" x="24" y="150" width="352" height="96"/></clipPath>')
st += ('<path class="st-divider" d="M150 176V242M290 160V242"/>'
       f'<path d="{arc}V242H24Z" fill="url(#st-fill)" clip-path="url(#st-reveal)"/>'
       f'<path class="st-arc" d="{arc}"/>'
       f'<circle class="st-dot" r="5"><animateMotion dur="8s" repeatCount="indefinite" path="{arc}" keyPoints="0;1;1" keyTimes="0;.86;1" calcMode="spline" keySplines=".45 0 .4 1;0 0 1 1"/></circle>'
       '<text class="ms-label" x="60" y="254">Setup</text><text class="ms-label" x="206" y="254">Turn</text><text class="ms-label" x="322" y="254">Payoff</text>')
scenes['story'] = svg('ms-story', 'A storyboard drawing itself shot by shot, the script typing out, and a three-act story arc with a dot travelling through it', st, st_defs)

json.dump(scenes, open(OUT_SVG, 'w'))

CSS = r"""
/* Services motion graphics (built by build_scenes.py). One 8-second loop per scene.
   Scenes only run while on screen (skills.js adds .is-live) and hold a still frame when motion is reduced. */
.mg2{--ms-text:#9aa1ad;--ms-line:#ffffff17;--ms-panel:#ffffff07;font-family:'Space Grotesk',Arial,sans-serif}
.mg2 *{animation-duration:8s;animation-iteration-count:infinite;animation-timing-function:cubic-bezier(.65,0,.35,1)}
.mg2:not(.is-live) *{animation-play-state:paused!important}
.ms-chrome circle{fill:#ffffff1f}.ms-chrome circle:first-child{fill:#ff6b5f99}
.ms-chrome text{font-size:9px;fill:var(--ms-text);letter-spacing:.02em}
.ms-label{font-size:8.5px;fill:var(--ms-text)}
.ms-tag{font-size:8px;font-weight:600;letter-spacing:.14em;fill:#fff;opacity:.75}
.ms-panel{fill:var(--ms-panel);stroke:var(--ms-line)}
.ms-frame{fill:none;stroke:#ffffff26}
.ms-lane{fill:#ffffff06}
.ms-ruler{stroke:#ffffff2a;stroke-width:1}
.ms-playline{stroke:#fff;stroke-width:1.4;opacity:.9}
.ms-playhead{fill:#fff}
.mg2 g[transform],.mg2 path[transform]{transform-box:view-box;transform-origin:0 0}
.mg2 [class*="ed-"],.mg2 [class*="sh-"],.mg2 [class*="mo-"],.mg2 [class*="so-"],.mg2 [class*="po-"],.mg2 [class*="st-"]{transform-box:fill-box}

/* 1. edit */
.ed-shot{opacity:0;animation-timing-function:steps(1,end)}
.ed-s1{animation-name:ed-s1}.ed-s2{animation-name:ed-s2}.ed-s3{animation-name:ed-s3}
@keyframes ed-s1{0%,29%{opacity:1}29.5%,100%{opacity:0}}
@keyframes ed-s2{0%,29%{opacity:0}29.5%,58.6%{opacity:1}59%,100%{opacity:0}}
@keyframes ed-s3{0%,58.6%{opacity:0}59%,96%{opacity:1}100%{opacity:0}}
.ed-s1{opacity:1}
.ed-win{fill:var(--ui-accent);opacity:.7}
.ed-prog{fill:#fff;opacity:.85;transform-origin:left center;animation-name:ed-prog;animation-timing-function:linear}
@keyframes ed-prog{0%{transform:scaleX(0)}88%,100%{transform:scaleX(1)}}
.ed-wheelring{fill:none;stroke:#ffffff2e;stroke-width:6;stroke-dasharray:4 3}
.ed-dot{fill:#fff;stroke:var(--ui-accent);stroke-width:1.4}
.ed-track{fill:#ffffff1c}
.ed-knob{fill:#fff;stroke:var(--ui-accent);stroke-width:1.4;animation-name:ed-knob}
.ed-k1{animation-delay:-2.6s}.ed-k2{animation-delay:-5.1s}
@keyframes ed-knob{0%,100%{transform:translateX(0)}25%{transform:translateX(16px)}55%{transform:translateX(-10px)}80%{transform:translateX(24px)}}
.ed-title rect{fill:#f2b45c}.ed-title text{font-size:7.5px;font-weight:600;fill:#2b1a05}
.ed-title{transform-origin:left center;animation-name:ed-title}
@keyframes ed-title{0%,38%{transform:scaleX(0);opacity:0}43%,94%{transform:scaleX(1);opacity:1}100%{transform:scaleX(1);opacity:0}}
.ed-c1{fill:var(--ui-accent)}.ed-c2{fill:var(--ui-secondary)}.ed-c3{fill:var(--ui-accent);opacity:.7}
.ed-gap{fill:#101114;opacity:0;animation-name:ed-gap}
@keyframes ed-gap{0%,68%{opacity:0}69%,96%{opacity:1}100%{opacity:0}}
.ed-razor{stroke:#ff8a5c;stroke-width:1.6;opacity:0;animation-name:ed-razor}
@keyframes ed-razor{0%,64%{opacity:0;transform:translateY(-8px)}67%{opacity:1;transform:none}72%{opacity:1}76%,100%{opacity:0}}
.ed-wa rect{fill:var(--ui-accent);opacity:.8}.ed-wb rect{fill:var(--ui-secondary);opacity:.75}
.ed-b0,.ed-b1,.ed-b2,.ed-b3{transform-origin:center;animation-name:ed-bar;animation-duration:1.2s;animation-timing-function:ease-in-out}
.ed-b1{animation-delay:-.3s}.ed-b2{animation-delay:-.6s}.ed-b3{animation-delay:-.9s}
@keyframes ed-bar{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.45)}}
.ed-play{animation-name:ed-play;animation-timing-function:linear}
@keyframes ed-play{0%{transform:translateX(0);opacity:1}88%{transform:translateX(324px);opacity:1}92%{transform:translateX(324px);opacity:0}96%{transform:translateX(0);opacity:0}100%{transform:translateX(0);opacity:1}}

/* 2. shoot */
.sh-thirds{stroke:#ffffff1a;stroke-width:1;stroke-dasharray:3 4}
.sh-corners{stroke:#ffffffb0;stroke-width:2;fill:none}
.sh-box{stroke:#fff;stroke-width:2;fill:none;transform-origin:center;animation-name:sh-box}
@keyframes sh-box{0%,16%{transform:scale(1.45);stroke:#fff;opacity:.55}30%{transform:scale(.96);stroke:#fff;opacity:1}34%,84%{transform:scale(1);stroke:#8ff0b8;opacity:1}92%,100%{transform:scale(1.45);stroke:#fff;opacity:.55}}
.sh-lock{font-size:8px;letter-spacing:.2em;fill:#8ff0b8;opacity:0;animation-name:sh-lock}
@keyframes sh-lock{0%,32%{opacity:0}36%,82%{opacity:1}86%,100%{opacity:0}}
.sh-hud text{font-size:8.5px;fill:#e8ece9;letter-spacing:.06em}
.sh-rec{fill:#ff4d4d;animation-name:sh-rec;animation-duration:1s;animation-timing-function:steps(1,end)}
@keyframes sh-rec{0%,55%{opacity:1}56%,100%{opacity:.15}}
.sh-bat{fill:none;stroke:#e8ece9;stroke-width:1}.sh-batfill{fill:#8ff0b8}
.sh-scale{stroke:#ffffff80;stroke-width:1}
.sh-needle{fill:#8ff0b8;animation-name:sh-needle}
@keyframes sh-needle{0%{transform:translateX(-34px)}25%{transform:translateX(22px)}45%,85%{transform:translateX(0)}100%{transform:translateX(-34px)}}
.sh-m1,.sh-m2{fill:#8ff0b8;opacity:.85;transform-origin:bottom center;animation-name:sh-meter;animation-duration:.9s;animation-timing-function:ease-in-out}
.sh-m2{animation-delay:-.4s}
@keyframes sh-meter{0%,100%{transform:scaleY(.35)}30%{transform:scaleY(.8)}60%{transform:scaleY(.5)}80%{transform:scaleY(.95)}}
.sh-bokeh{animation-name:sh-drift;animation-timing-function:ease-in-out}
@keyframes sh-drift{0%,100%{transform:translate(0,0)}50%{transform:translate(-6px,3px)}}

/* 3. motion */
.mo-grid circle{fill:#ffffff22}
.mo-path{fill:none;stroke:#ffffff40;stroke-width:1.4;stroke-dasharray:4 5}
.mo-key{fill:#101114;stroke:var(--ui-accent);stroke-width:1.6}
.mo-obj rect,.mo-ghost rect{fill:var(--ui-accent)}
.mo-core{fill:#fff}
.mo-axis{stroke:#ffffff26;fill:none}
.mo-speed{fill:none;stroke-width:2.6;stroke-linecap:round}
.mo-handles path{stroke:#ffffff40;stroke-width:1}.mo-handles circle{fill:#101114;stroke:#fff;stroke-width:1.4}
.mo-play{animation-name:mo-play;animation-timing-function:linear}
@keyframes mo-play{0%{transform:translateX(0)}42%{transform:translateX(320px)}52%{transform:translateX(320px)}94%{transform:translateX(0)}100%{transform:translateX(0)}}

/* 4. social */
.so-phone{fill:#0b0c10;stroke:#ffffff40;stroke-width:1.5}
.so-notch{fill:#0b0c10}
.so-feed{animation-name:so-feed}
@keyframes so-feed{0%,28%{transform:translateY(0)}33%,61%{transform:translateY(-206px)}66%,94%{transform:translateY(-412px)}99%,100%{transform:translateY(-618px)}}
.so-progress-bg{fill:#ffffff40}.so-progress{fill:#fff;transform-origin:left center;animation-name:so-prog;animation-timing-function:linear}
@keyframes so-prog{0%{transform:scaleX(0)}28%{transform:scaleX(1)}33%{transform:scaleX(0)}61%{transform:scaleX(1)}66%{transform:scaleX(0)}94%{transform:scaleX(1)}100%{transform:scaleX(0)}}
.so-heart{fill:none;stroke:#fff;stroke-width:1.6;transform-origin:center;animation-name:so-heart}
@keyframes so-heart{0%,8%,36%,41%,69%,74%{fill:transparent;stroke:#fff;transform:scale(1)}11%,44%,77%{fill:#ff4d6d;stroke:#ff4d6d;transform:scale(1.35)}15%,30%,48%,63%,81%,94%{fill:#ff4d6d;stroke:#ff4d6d;transform:scale(1)}100%{fill:transparent;stroke:#fff}}
.so-icon{fill:none;stroke:#fff;stroke-width:1.5}
.so-float path{fill:#ff4d6d}
.so-float{opacity:0;animation-name:so-float;animation-timing-function:cubic-bezier(.2,.6,.3,1)}
.so-f1{animation-delay:.25s}.so-f2{animation-delay:.5s}
@keyframes so-float{0%,10%{opacity:0;transform:translate(0,0)}12%{opacity:1}26%{opacity:0;transform:translate(-14px,-70px)}43%{opacity:0;transform:translate(0,0)}45%{opacity:1}59%{opacity:0;transform:translate(12px,-70px)}76%{opacity:0;transform:translate(0,0)}78%{opacity:1}92%,100%{opacity:0;transform:translate(-8px,-70px)}}
.so-big{font-size:22px;font-weight:600;fill:#fff;letter-spacing:-.02em}
.so-spark{fill:none;stroke:var(--ui-accent);stroke-width:2;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:120;animation-name:so-spark}
@keyframes so-spark{0%{stroke-dashoffset:120}40%,90%{stroke-dashoffset:0}100%{stroke-dashoffset:120}}
.so-chip rect{fill:color-mix(in srgb,var(--ui-accent) 22%,transparent);stroke:var(--ui-accent)}.so-chip text{font-size:8px;fill:#fff;font-weight:600}
.so-chip{transform-origin:center;animation-name:so-chip}
@keyframes so-chip{0%,40%{opacity:0;transform:translateY(6px) scale(.8)}46%,88%{opacity:1;transform:none}94%,100%{opacity:0}}
.so-fmt rect{fill:#ffffff08;stroke:#ffffff26}.so-fmt text{font-size:8.5px;fill:var(--ms-text)}
.so-fmt rect,.so-fmt text{animation-timing-function:steps(1,end)}
.so-fmt0 rect{animation-name:so-on0}.so-fmt1 rect{animation-name:so-on1}.so-fmt2 rect{animation-name:so-on2}
.so-fmt0 text{animation-name:so-t0}.so-fmt1 text{animation-name:so-t1}.so-fmt2 text{animation-name:so-t2}
@keyframes so-on0{0%,33%{fill:var(--ui-accent);stroke:var(--ui-accent)}34%,100%{fill:#ffffff08;stroke:#ffffff26}}
@keyframes so-on1{0%,33%{fill:#ffffff08;stroke:#ffffff26}34%,66%{fill:var(--ui-accent);stroke:var(--ui-accent)}67%,100%{fill:#ffffff08;stroke:#ffffff26}}
@keyframes so-on2{0%,66%{fill:#ffffff08;stroke:#ffffff26}67%,100%{fill:var(--ui-accent);stroke:var(--ui-accent)}}
@keyframes so-t0{0%,33%{fill:#1a1208}34%,100%{fill:var(--ms-text)}}
@keyframes so-t1{0%,33%{fill:var(--ms-text)}34%,66%{fill:#1a1208}67%,100%{fill:var(--ms-text)}}
@keyframes so-t2{0%,66%{fill:var(--ms-text)}67%,100%{fill:#1a1208}}
.so-toast rect{fill:#16181d;stroke:#ffffff26}.so-toast circle{fill:#8ff0b8}.so-toast text{font-size:8.5px;fill:#e8ece9}
.so-toast{animation-name:so-toast}
@keyframes so-toast{0%,78%{opacity:0;transform:translateY(10px)}83%,96%{opacity:1;transform:none}100%{opacity:0}}

/* 5. podcast */
.po-pg{opacity:0;animation-timing-function:steps(1,end)}
.po-p0{opacity:1;animation-name:po-p0}.po-p1{animation-name:po-p1}.po-p2{animation-name:po-p2}
@keyframes po-p0{0%,33%{opacity:1}33.5%,100%{opacity:0}}
@keyframes po-p1{0%,33%{opacity:0}33.5%,66%{opacity:1}66.5%,100%{opacity:0}}
@keyframes po-p2{0%,66%{opacity:0}66.5%,100%{opacity:1}}
.po-live rect{fill:#ff4d4d}.po-live circle{fill:#fff;animation-name:sh-rec;animation-duration:1s;animation-timing-function:steps(1,end)}.po-live text{font-size:7.5px;font-weight:700;fill:#fff;letter-spacing:.12em}
.po-tileframe{fill:none;stroke:#ffffff26;stroke-width:1.2;animation-timing-function:steps(1,end)}
.po-tilelabel{font-size:7.5px;fill:#e8ece9}
.po-t0 .po-tileframe{animation-name:po-f0}.po-t1 .po-tileframe{animation-name:po-f1}.po-t2 .po-tileframe{animation-name:po-f2}
@keyframes po-f0{0%,33%{stroke:#ff4d4d;stroke-width:2.4}33.5%,100%{stroke:#ffffff26;stroke-width:1.2}}
@keyframes po-f1{0%,33%{stroke:#ffffff26;stroke-width:1.2}33.5%,66%{stroke:#ff4d4d;stroke-width:2.4}66.5%,100%{stroke:#ffffff26;stroke-width:1.2}}
@keyframes po-f2{0%,66%{stroke:#ffffff26;stroke-width:1.2}66.5%,100%{stroke:#ff4d4d;stroke-width:2.4}}
.po-wa rect{fill:var(--ui-accent)}.po-wb rect{fill:#c7e98f;opacity:.75}
.po-wave rect{transform-origin:center;animation-name:po-bar;animation-duration:.9s;animation-timing-function:ease-in-out}
.po-b1{animation-delay:-.18s}.po-b2{animation-delay:-.36s}.po-b3{animation-delay:-.54s}.po-b4{animation-delay:-.72s}
.po-wb rect{animation-name:po-bar2;animation-duration:1.15s}
@keyframes po-bar{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.3)}}
@keyframes po-bar2{0%,100%{transform:scaleY(.4)}50%{transform:scaleY(1)}}
.po-mbg{fill:#ffffff10}
.po-m{fill:#8fd46b;transform-origin:bottom center;animation-name:sh-meter;animation-duration:.8s;animation-timing-function:ease-in-out}
.po-m1{animation-delay:-.35s;fill:#c7e98f}

/* 6. story */
.st-card{fill:#ffffff08;stroke:#ffffff26}
.st-sketch{fill:none;stroke:#e8ece9;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1;stroke-dashoffset:1}
.st-p0 .st-sketch{animation-name:st-d0}.st-p1 .st-sketch{animation-name:st-d1}.st-p2 .st-sketch{animation-name:st-d2}.st-p3 .st-sketch{animation-name:st-d3}
@keyframes st-d0{0%{stroke-dashoffset:1}12%,88%{stroke-dashoffset:0}96%,100%{stroke-dashoffset:1}}
@keyframes st-d1{0%,12%{stroke-dashoffset:1}24%,88%{stroke-dashoffset:0}96%,100%{stroke-dashoffset:1}}
@keyframes st-d2{0%,24%{stroke-dashoffset:1}36%,88%{stroke-dashoffset:0}96%,100%{stroke-dashoffset:1}}
@keyframes st-d3{0%,36%{stroke-dashoffset:1}48%,88%{stroke-dashoffset:0}96%,100%{stroke-dashoffset:1}}
.st-p0 .st-card{animation-name:st-c0}.st-p1 .st-card{animation-name:st-c1}.st-p2 .st-card{animation-name:st-c2}.st-p3 .st-card{animation-name:st-c3}
@keyframes st-c0{0%,12%{stroke:var(--ui-accent)}13%,100%{stroke:#ffffff26}}
@keyframes st-c1{0%,12%{stroke:#ffffff26}13%,24%{stroke:var(--ui-accent)}25%,100%{stroke:#ffffff26}}
@keyframes st-c2{0%,24%{stroke:#ffffff26}25%,36%{stroke:var(--ui-accent)}37%,100%{stroke:#ffffff26}}
@keyframes st-c3{0%,36%{stroke:#ffffff26}37%,48%{stroke:var(--ui-accent)}49%,100%{stroke:#ffffff26}}
.st-arrow{fill:none;stroke:var(--ui-accent);stroke-width:1.4;stroke-dasharray:1;stroke-dashoffset:1}
.st-a0{animation-name:st-d1}.st-a1{animation-name:st-d2}.st-a2{animation-name:st-d3}
.st-num{fill:var(--ui-accent)}
.st-slug{font-size:8.5px;font-weight:600;letter-spacing:.12em;fill:#e8ece9}
.st-line{fill:#ffffff30;transform-origin:left center;transform:scaleX(0)}
.st-l0{animation-name:st-t0}.st-l1{animation-name:st-t1}.st-l2{animation-name:st-t2}
@keyframes st-t0{0%,48%{transform:scaleX(0)}56%,90%{transform:scaleX(1)}96%,100%{transform:scaleX(0)}}
@keyframes st-t1{0%,56%{transform:scaleX(0)}64%,90%{transform:scaleX(1)}96%,100%{transform:scaleX(0)}}
@keyframes st-t2{0%,64%{transform:scaleX(0)}72%,90%{transform:scaleX(1)}96%,100%{transform:scaleX(0)}}
.st-note rect{fill:#f2e7a8;opacity:.92}.st-note text{font-size:8px;fill:#2b2508}
.st-note{animation-name:st-note;transform-origin:center}
@keyframes st-note{0%,70%{opacity:0;transform:rotate(-6deg) translateY(8px)}76%,92%{opacity:1;transform:rotate(-2deg)}98%,100%{opacity:0}}
.st-divider{stroke:#ffffff1f;stroke-dasharray:3 4}
.st-arc{fill:none;stroke:var(--ui-accent);stroke-width:2.4;stroke-linecap:round}
.st-dot{fill:#fff;stroke:var(--ui-accent);stroke-width:2.4}
.st-revealrect{transform-origin:left center;animation-name:st-reveal;animation-timing-function:cubic-bezier(.45,0,.4,1)}
@keyframes st-reveal{0%{transform:scaleX(0)}86%,96%{transform:scaleX(1)}100%{transform:scaleX(0)}}

/* phones: smaller text inside the scenes is decorative, so keep it readable by simplifying a little */
@media (max-width:760px){.ms-chrome text:last-child{display:none}}
@media (prefers-reduced-motion:reduce){.mg2 *{animation:none!important}.st-sketch,.st-arrow{stroke-dashoffset:0}.st-line{transform:none}.sh-lock{opacity:1}}
"""
open(OUT_CSS, 'w').write(CSS)
print('ok', {k: len(v) for k, v in scenes.items()})
