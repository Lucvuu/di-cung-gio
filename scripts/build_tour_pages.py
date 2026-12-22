"""Generate one static page per tour: tours/<slug>.html, plus sitemap.xml.

Source of truth: scripts/parsed_tours.json (the same file generate_main_js.py embeds).
Run from the repo root:  python scripts/build_tour_pages.py
"""
import html
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = 'https://lucvuu.github.io/di-cung-gio/'
BRAND = 'Trekking Đi Cùng Gió'
HOTLINE = '0965983302'
HOTLINE_TXT = '0965 983 302'
ADDRESS = '126 Trần Tử Bình, Cầu Giấy, Hà Nội'

e = html.escape


def vnd(n):
    return f'{n:,}'.replace(',', '.') + 'đ'


def altitude_m(text):
    """'2.868m' -> 2868, 'Mặt hồ sông Đà' -> None."""
    m = re.search(r'(\d{1,3}(?:\.\d{3})+|\d+)\s*m\b', text or '')
    return int(m.group(1).replace('.', '')) if m else None


def first_km(text):
    m = re.search(r'(\d+(?:[.,]\d+)?)\s*(?:–|-)?\s*(?:\d+(?:[.,]\d+)?\s*)?km', text or '', re.I)
    return float(m.group(1).replace(',', '.')) if m else None


def is_day_label(label):
    return re.match(r'^(Ngày|Đêm)\s*\d+', label or '', re.I) is not None


# --------------------------------------------------------------------------
# Route ("Cung đường"): waypoints from tour['trail'], drawn on a simulated
# elevation profile. Known altitudes are real; the curve between them is not.
# --------------------------------------------------------------------------
W, H = 1000, 300
PAD_L, PAD_R, PAD_T, PAD_B = 28, 28, 70, 14
KIND_TAG = {'start': 'Xuất phát', 'summit': 'Đỉnh', 'end': 'Kết thúc'}


def kind_tag(kind, name):
    if kind == 'camp':
        return 'Ngủ lán' if 'lán' in name.lower() else 'Nghỉ đêm'
    return KIND_TAG.get(kind, '')


def trail(tour):
    """Flatten tour['trail'] into days with per-day km and ordered points (x in km)."""
    t = tour.get('trail')
    if not t:
        return None
    total = first_km(tour['trekDistance']) or 0
    days = [dict(d) for d in t['days']]
    rest = total - sum(d.get('km', 0) for d in days)
    unknown = sum(1 for d in days if not d.get('km'))
    for d in days:
        d['est'] = not d.get('km') and len(days) > 1
        d['km'] = d.get('km') or (rest / unknown if unknown else 0)
    pts, x0 = [], 0.0
    for di, d in enumerate(days):
        n = len(d['points'])
        for i, (name, kind, *alt) in enumerate(d['points']):
            f = i / (n - 1) if di == 0 and n > 1 else (i + 1) / n
            pts.append({'name': name, 'kind': kind, 'alt': alt[0] if alt else None, 'day': di, 'x': x0 + f * d['km']})
        x0 += d['km']
    for i, q in enumerate(pts):
        q['n'] = i + 1
    return {'from': t['from'], 'days': days, 'points': pts, 'total': total, 'summit': altitude_m(tour['altitude'])}


def estimate_heights(pts, summit):
    """Altitude per point: known ones as given, the rest interpolated (unlabelled on the page)."""
    known = [q['alt'] for q in pts if q['alt']] + [summit]
    lo = min(known)
    start = pts[0]['alt'] or (lo - 0.35 * (summit - lo) if lo < summit else summit * 0.45)
    v = [q['alt'] for q in pts]
    v[0] = start
    if not v[-1]:
        v[-1] = start
    camps = {}
    for i, q in enumerate(pts):
        if v[i]:
            continue
        if q['kind'] == 'camp' and camps:  # back at the same camp
            v[i] = list(camps.values())[-1]
            continue
        j = next(k for k in range(i - 1, -1, -1) if v[k])
        k = next(k for k in range(i + 1, len(v)) if v[k])
        v[i] = v[j] + (v[k] - v[j]) * (i - j) / (k - j)
        if q['kind'] == 'camp':
            camps[q['name']] = v[i]
    return v


def monotone(xs, ys):
    """Fritsch–Carlson monotone cubic: smooth, never overshoots the summit."""
    n = len(xs)
    d = [(ys[i + 1] - ys[i]) / (xs[i + 1] - xs[i]) for i in range(n - 1)]
    m = [d[0]] + [0 if d[i - 1] * d[i] <= 0 else (d[i - 1] + d[i]) / 2 for i in range(1, n - 1)] + [d[-1]]
    for i in range(n - 1):
        if d[i] == 0:
            m[i] = m[i + 1] = 0
            continue
        a, b = m[i] / d[i], m[i + 1] / d[i]
        h = a * a + b * b
        if h > 9:
            t = 3 / math.sqrt(h)
            m[i], m[i + 1] = t * a * d[i], t * b * d[i]

    def f(x):
        i = max(0, min(n - 2, next((k for k in range(n - 1) if x <= xs[k + 1]), n - 2)))
        hgt = xs[i + 1] - xs[i]
        t = (x - xs[i]) / hgt
        return ((2 * t**3 - 3 * t**2 + 1) * ys[i] + (t**3 - 2 * t**2 + t) * hgt * m[i]
                + (-2 * t**3 + 3 * t**2) * ys[i + 1] + (t**3 - t**2) * hgt * m[i + 1])
    return f


def chart_html(r, title):
    pts, total, summit = r['points'], r['total'], r['summit']
    v = estimate_heights(pts, summit)
    vmin = min(v) - 0.12 * (summit - min(v))
    iw, ih = W - PAD_L - PAD_R, H - PAD_T - PAD_B
    X = lambda x: PAD_L + x / total * iw
    Y = lambda h: PAD_T + (1 - (h - vmin) / (summit - vmin)) * ih
    xs = [q['x'] for q in pts]
    f = monotone(xs, v)
    line = 'M' + ' L'.join(f'{X(x):.1f},{Y(f(x)):.1f}' for x in (total * i / 160 for i in range(161)))
    area = f'{line} L{X(total):.1f},{H} L{X(0):.1f},{H} Z'

    bands, acc = [], 0.0
    for i, d in enumerate(r['days']):
        if i:
            bands.append(f'<line x1="{X(acc):.1f}" x2="{X(acc):.1f}" y1="24" y2="{H}" stroke="#1E4D3B" stroke-opacity=".25" stroke-dasharray="4 6" vector-effect="non-scaling-stroke"/>')
        acc += d['km']

    marks = []
    for q, h in zip(pts, v):
        left, top = X(q['x']) / W * 100, Y(f(q['x'])) / H * 100
        cls = {'summit': 'bg-amber-400 text-gray-900 ring-amber-100', 'camp': 'bg-white text-forest ring-forest/30 border-2 border-forest'}.get(q['kind'], 'bg-forest text-white ring-white')
        marks.append(f'<button type="button" data-wp="{q["n"]}" data-wp-name="{e(q["name"])}" data-wp-alt="{vnd(q["alt"])[:-1] + " m" if q["alt"] else ""}" class="route-mark absolute w-6 h-6 -ml-3 -mt-3 rounded-full ring-4 {cls} text-[11px] font-bold flex items-center justify-center shadow-sm tabular-nums" style="left:{left:.2f}%;top:{top:.2f}%" title="{e(q["name"])}" aria-label="Mốc {q["n"]}: {e(q["name"])}">{q["n"]}</button>')
        if q['kind'] == 'summit':
            align = '-translate-x-full' if left > 82 else ('' if left < 18 else '-translate-x-1/2')
            marks.append(f'<span class="absolute {align} -mt-12 whitespace-nowrap rounded-full bg-forest text-white px-2.5 py-1 text-xs sm:text-sm font-extrabold shadow" style="left:{left:.2f}%;top:{top:.2f}%">▲ {vnd(summit)[:-1]} m</span>')

    return f'''<div class="relative">
              <svg viewBox="0 0 {W} {H}" preserveAspectRatio="none" class="w-full h-44 sm:h-auto block" role="img" aria-label="Biểu đồ mô phỏng độ cao cung đường {e(title)}">
                <defs>
                  <linearGradient id="elev-fill" x1="0" x2="0" y1="0" y2="1">
                    <stop offset="0" stop-color="#1E4D3B" stop-opacity=".32"/>
                    <stop offset="1" stop-color="#1E4D3B" stop-opacity=".03"/>
                  </linearGradient>
                </defs>
                {''.join(bands)}
                <path d="{area}" fill="url(#elev-fill)"/>
                <path id="elev-line" d="{line}" fill="none" stroke="#1E4D3B" stroke-width="3.5" vector-effect="non-scaling-stroke" stroke-linejoin="round" stroke-linecap="round" pathLength="1" stroke-dasharray="1">
                  <animate id="elev-draw" attributeName="stroke-dashoffset" from="1" to="0" dur="3.2s" begin="indefinite" fill="freeze" calcMode="spline" keySplines=".4 0 .2 1" keyTimes="0;1"/>
                </path>
                <circle r="8" fill="#fff" stroke="#F59E0B" stroke-width="4" visibility="hidden">
                  <set attributeName="visibility" to="visible" begin="elev-walk.begin"/>
                  <animateMotion id="elev-walk" dur="3.2s" begin="indefinite" fill="freeze" calcMode="spline" keySplines=".4 0 .2 1" keyTimes="0;1" keyPoints="0;1" path="{line}"/>
                </circle>
              </svg>
              {''.join(marks)}
            </div>'''


def route_columns(r):
    """Day headers + numbered waypoint lists, column widths matching the chart's day bands."""
    days = r['days']
    cols = ' '.join(f'minmax(0,{d["km"] / r["total"]:.4f}fr)' for d in days) if r['total'] else f'repeat({len(days)},minmax(0,1fr))'
    out = []
    for i, d in enumerate(days):
        items = []
        for q in (q for q in r['points'] if q['day'] == i):
            badge = {'summit': 'bg-amber-400 text-gray-900', 'camp': 'bg-white text-forest border-2 border-forest'}.get(q['kind'], 'bg-forest text-white')
            tag = 'Điểm chính' if q['kind'] == 'summit' and not r['summit'] else kind_tag(q['kind'], q['name'])
            meta = ' · '.join(x for x in (tag, f'{vnd(q["alt"])[:-1]} m' if q['alt'] else '') if x)
            items.append(f'''<li data-wp="{q["n"]}" class="route-wp-item flex gap-2"><span class="mt-0.5 w-5 h-5 shrink-0 rounded-full {badge} text-[11px] font-bold flex items-center justify-center tabular-nums">{q["n"]}</span><span class="min-w-0"><span class="block font-semibold text-gray-800 leading-snug">{e(q["name"])}</span>{f'<span class="block text-[11px] text-gray-500 tabular-nums">{e(meta)}</span>' if meta else ''}</span></li>''')
        km = f' · {"~" if d["est"] else ""}{round(d["km"]) if d["est"] else d["km"]:g} km'.replace('.', ',') if d['km'] else ''
        single = len(days) == 1
        out.append(f'''<div class="min-w-0 px-2 sm:px-3 {'' if i == 0 else 'border-l border-dashed border-forest/20'}">
                <p class="text-[11px] font-bold uppercase tracking-wider text-amber-800">{e(d["day"])}{km}</p>
                <ol class="mt-2 {'grid grid-cols-2 sm:grid-cols-3 gap-x-4 gap-y-3' if single else 'space-y-3'} text-[13px]">{''.join(items)}</ol>
              </div>''')
    return f'<div class="grid mt-3" style="grid-template-columns:{cols}">{"".join(out)}</div>'


def route_strip(tour, r):
    """Hà Nội → bus → base village → trek → back: the whole trip in one line."""
    first = tour['itinerary'][0]['day']
    night = re.match(r'^(Ngày|Đêm)\s*0\b', first, re.I)
    late = re.match(r'(\d{1,2})[:h]', first)
    late = late and int(late.group(1)) >= 18
    legs = []
    if tour['routeSteps'][0] == 'Hà Nội':
        legs.append(('bus', f'Hà Nội → {r["from"]}', 'xe giường nằm đi đêm' if night else ('xe ô tô đi đêm' if late else 'xe ô tô')))
    dist, extra, note = re.match(r'(?:Khoảng\s*)?(.*?km)\s*(?:trek\s*)?(.*?)\s*(?:\((.*)\))?$', tour['trekDistance']).groups()
    note = note or extra.lstrip('+ ')
    days_txt = f'{len(r["days"])} ngày đi bộ' if len(r['days']) > 1 else 'đi bộ trong ngày'
    legs.append(('footprints', f'Trek {dist}', ' · '.join(x for x in (note, days_txt) if x)))
    if legs[0][0] == 'bus':
        legs.append(('flag', 'Về Hà Nội', 'cùng xe của đoàn'))
    sep = '<i data-lucide="chevron-right" class="w-4 h-4 text-gray-300 shrink-0 hidden sm:block"></i>'
    return f'<div class="mt-5 flex flex-col sm:flex-row sm:flex-wrap sm:items-center gap-2 sm:gap-3">' + sep.join(
        f'''<div class="flex items-center gap-2.5 rounded-2xl bg-white ring-1 ring-gray-100 px-3 py-2 shadow-sm"><span class="w-8 h-8 rounded-full bg-forest/10 text-forest flex items-center justify-center shrink-0"><i data-lucide="{ic}" class="w-4 h-4"></i></span><span class="leading-tight"><span class="block text-sm font-bold text-gray-900 sm:whitespace-nowrap">{e(t)}</span><span class="block text-[11px] text-gray-500">{e(s)}</span></span></div>'''
        for ic, t, s in legs) + '</div>'


# --------------------------------------------------------------------------
# Page sections
# --------------------------------------------------------------------------
POLICY_ITEMS = [
    ('rotate-ccw', 'Hoàn và huỷ tour', '''
      <ul class="space-y-2">
        <li><strong>Huỷ trước 10 ngày:</strong> hoàn 100% chi phí đã thanh toán hoặc đặt cọc.</li>
        <li><strong>Huỷ từ 5 – 10 ngày:</strong> bảo lưu suất đi sang tour khác trong vòng 45 ngày.</li>
        <li><strong>Huỷ dưới 5 ngày:</strong> không hoàn, không bảo lưu (xe, porter, lán nghỉ và thực phẩm đã thanh toán cố định).</li>
        <li class="text-gray-500 italic">Tour mùa vụ ngắn ngày (như Cúc Phương mùa bướm): huỷ trước 15 ngày hoàn 100%, 5 – 10 ngày bảo lưu 45 ngày, dưới 5 ngày không hoàn.</li>
      </ul>'''),
    ('baby', 'Giá trẻ em và phụ thu', '''
      <ul class="space-y-2">
        <li><strong>Trẻ em 5 – 9 tuổi:</strong> 75% giá tour người lớn (suất ăn và chỗ ngồi riêng).</li>
        <li><strong>Khách quốc tịch nước ngoài:</strong> phụ thu 200.000đ/khách (khai báo an ninh, giấy phép biên phòng vùng cao).</li>
      </ul>'''),
    ('heart-pulse', 'Sức khoẻ và trách nhiệm cá nhân', '''
      <ul class="space-y-2">
        <li>Mang theo CCCD/Hộ chiếu bản gốc khi tham gia tour.</li>
        <li>Bạn tự chịu trách nhiệm về thể lực và sức khoẻ (tim mạch, huyết áp, tiền sử bệnh…). Có bệnh nền, hãy báo trước để leader sắp xếp.</li>
        <li>Tự bảo quản tư trang cá nhân suốt hành trình.</li>
        <li>Không xả rác, không bẻ cành hái hoa, mang 100% rác xuống núi.</li>
      </ul>'''),
]

NAV = [('home', 'Tổng quan'), ('route', 'Cung đường'), ('about', 'Giới thiệu'), ('schedule', 'Lịch trình'),
       ('notice', 'Chi phí & lưu ý'), ('images', 'Ảnh'), ('related', 'Tour tương tự')]


def difficulty_bars(level, light=False):
    on = 'bg-amber-400' if light else 'bg-forest'
    off = 'bg-white/25' if light else 'bg-gray-200'
    bars = ''.join(f'<span class="h-3 w-[6px] rounded-full {on if i < level else off}"></span>' for i in range(5))
    return f'<span class="inline-flex items-end gap-[3px]" role="img" aria-label="Độ khó {level} trên 5">{bars}</span>'


def asset(path):
    """Tour data stores paths relative to the site root; pages live one level down."""
    return '../' + path.lstrip('/')


def related_tours(tour, tours, n=6):
    others = [t for t in tours if t['id'] != tour['id']]
    others.sort(key=lambda t: (t['category'] != tour['category'],
                               abs(t['difficultyLevel'] - tour['difficultyLevel']), -t['reviews']))
    return others[:n]


def related_card(t):
    short_dist = re.sub(r'^Khoảng\s*', '', t['trekDistance']).split('(')[0].strip()
    return f'''
        <a href="{e(t['slug'])}.html" class="expedition-card group snap-start shrink-0 w-[82%] sm:w-auto bg-white rounded-2xl overflow-hidden border border-hairline flex flex-col">
          <div class="relative aspect-[4/3] overflow-hidden bg-pine">
            <img src="{e(asset(t['image']))}" alt="{e(t['title'])}" loading="lazy" class="expedition-card-img w-full h-full object-cover"/>
            <div class="absolute inset-0 bg-gradient-to-t from-black/35 via-transparent to-black/20"></div>
            <span class="absolute top-3 left-3 inline-flex items-center gap-1.5 rounded-full bg-pine/85 backdrop-blur-md text-white font-mono-tech text-xs font-semibold px-3 py-1">
              <span class="text-amber-300">{e(t['code'])}</span><span class="text-white/40">·</span><span>{e(t['altitude'])}</span>
            </span>
          </div>
          <div class="p-5 flex flex-col flex-1">
            <p class="font-mono-tech text-xs text-ink-secondary truncate">{e(t['location'])} · {e(short_dist)} · Độ khó {t['difficultyLevel']}/5</p>
            <h3 class="font-display text-lg font-extrabold text-ink leading-snug mt-1.5 line-clamp-2 group-hover:text-forest transition-colors">{e(t['title'])}</h3>
            <p class="mt-2 text-sm text-ink-secondary line-clamp-2 leading-relaxed">{e(t['shortSummary'])}</p>
            <div class="mt-auto pt-4">
              <div class="border-t border-hairline pt-3.5 flex items-center justify-between">
                <span class="font-mono-tech font-extrabold text-forest">{vnd(t['priceNum'])}</span>
                <span class="text-sm font-bold text-forest group-hover:translate-x-0.5 transition-transform inline-flex items-center gap-1">Chi tiết →</span>
              </div>
            </div>
          </div>
        </a>'''


def json_ld(tour, url, image):
    crumbs = {
        '@context': 'https://schema.org', '@type': 'BreadcrumbList',
        'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Trang chủ', 'item': SITE},
            {'@type': 'ListItem', 'position': 2, 'name': 'Tour', 'item': SITE + '#tours-section'},
            {'@type': 'ListItem', 'position': 3, 'name': tour['title'], 'item': url},
        ]}
    trip = {
        '@context': 'https://schema.org', '@type': 'TouristTrip',
        'name': tour['title'], 'description': tour['shortSummary'], 'image': image, 'url': url,
        'touristType': 'Trekking',
        'itinerary': {'@type': 'ItemList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': s} for i, s in enumerate(tour['routeSteps'])]},
        'offers': {'@type': 'Offer', 'price': tour['priceNum'], 'priceCurrency': 'VND', 'url': url + '#booking'},
        'provider': {'@type': 'TravelAgency', 'name': BRAND, 'telephone': '+84' + HOTLINE[1:], 'url': SITE,
                     'address': ADDRESS},
    }
    dump = lambda o: json.dumps(o, ensure_ascii=False).replace('</', '<\\/')
    return (f'<script type="application/ld+json">{dump(crumbs)}</script>\n'
            f'  <script type="application/ld+json">{dump(trip)}</script>')


def mark_times(text):
    return re.sub(r'\b(\d{1,2}[:h]\d{2})\b', r'<strong class="text-forest">\1</strong>', e(text))


def build_page(tour, tours):
    slug = tour['slug']
    url = f'{SITE}tours/{slug}.html'
    image_abs = SITE + tour['image'].lstrip('/')
    price = vnd(tour['priceNum'])
    r = trail(tour)
    p = r and r['summit'] and r['total']
    gallery = tour.get('gallery') or []
    nav = [n for n in NAV if not (n[0] == 'images' and len(gallery) < 2)]
    desc = f"{tour['shortSummary']} Giá {price}/người • {tour['duration']} • {tour['altitude']}."
    meta_desc = desc if len(desc) <= 160 else desc[:157].rsplit(' ', 1)[0] + '…'
    upcoming = json.dumps({'departureFrequency': tour['departureFrequency'], 'departureDates': tour['departureDates']}, ensure_ascii=False)

    stats = [
        ('mountain', 'Độ cao', e(tour['altitude'])),
        ('clock', 'Thời gian', e(tour['duration'])),
        ('footprints', 'Quãng đường', e(re.sub(r'^Khoảng\s*', '', tour['trekDistance']))),
        ('gauge', 'Độ khó', f"{difficulty_bars(tour['difficultyLevel'], light=True)} <span class=\"ml-1\">{tour['difficultyLevel']}/5</span>"),
        ('wallet', 'Giá / người', price),
    ]
    stats_html = ''.join(f'''
            <div class="rounded-2xl bg-white/10 backdrop-blur-md ring-1 ring-white/15 px-4 py-3">
              <div class="flex items-center gap-1.5 text-[11px] uppercase tracking-wider text-white/70"><i data-lucide="{ic}" class="w-3.5 h-3.5"></i>{lb}</div>
              <div class="mt-1 font-mono-tech text-base sm:text-lg font-bold flex items-center">{val}</div>
            </div>''' for ic, lb, val in stats)

    replay = ''
    if r:
        route_body = route_strip(tour, r) + '''
          <div class="mt-4 rounded-3xl bg-white p-3 sm:p-6 shadow-sm ring-1 ring-gray-100" data-chart>''' + (chart_html(r, tour['title']) if p else '') + '''
            <p id="route-wp-readout" class="mt-3 text-xs font-semibold text-forest bg-mint-soft/70 rounded-xl px-3 py-2 hidden" aria-live="polite"></p>''' + route_columns(r) + f'''
            <p class="mt-5 pt-4 border-t border-gray-100 text-xs text-gray-500">{'Di chuột hoặc chạm vào từng mốc số để đối chiếu trên biểu đồ. Độ cao ghi số là số liệu thật; dáng đường giữa các mốc là mô phỏng.' if p else 'Đi theo thứ tự số. Cung đường chi tiết leader phổ biến trước giờ xuất phát.'}</p>
          </div>'''
        if p:
            replay = '''<button type="button" data-replay class="inline-flex items-center gap-1.5 rounded-full border border-gray-200 px-3 py-1.5 text-xs font-semibold text-gray-700 hover:border-forest hover:text-forest"><i data-lucide="rotate-ccw" class="w-3.5 h-3.5"></i> Chạy lại</button>'''
    else:
        steps = ''.join(
            f'<li class="flex items-start gap-3"><span class="mt-0.5 w-6 h-6 shrink-0 rounded-full bg-forest text-white text-xs font-bold flex items-center justify-center">{i + 1}</span><span class="text-gray-700">{e(s)}</span></li>'
            for i, s in enumerate(tour['routeSteps']))
        route_body = f'''
          <div class="mt-5 rounded-3xl bg-white p-4 sm:p-6 shadow-sm ring-1 ring-gray-100">
            <ol class="grid sm:grid-cols-2 gap-3 text-sm">{steps}</ol>
          </div>'''

    timeline = ''.join(f'''
            <li class="relative pl-10 pb-8 last:pb-0">
              <span class="absolute left-0 top-0 w-7 h-7 rounded-full bg-forest text-white flex items-center justify-center"><i data-lucide="{'flag' if i == len(tour['itinerary']) - 1 else 'map-pin'}" class="w-3.5 h-3.5"></i></span>
              <span class="absolute left-[13px] top-8 bottom-1 w-px bg-forest/20"></span>
              <p class="text-xs font-bold uppercase tracking-wider text-amber-800">{e(d['day'])}</p>
              <h3 class="mt-0.5 font-bold text-gray-900 text-lg">{e(d['title'])}</h3>
              <p class="mt-1.5 text-gray-600 leading-relaxed">{mark_times(d['desc'])}</p>
            </li>''' for i, d in enumerate(tour['itinerary']))

    included = ''.join(f'<li class="flex gap-2.5"><i data-lucide="check" class="w-4 h-4 mt-1 shrink-0 text-forest"></i><span>{e(x)}</span></li>' for x in tour['included'])
    excluded = ''.join(f'<li class="flex gap-2.5"><i data-lucide="x" class="w-4 h-4 mt-1 shrink-0 text-rose-500"></i><span>{e(x)}</span></li>' for x in tour.get('excluded', []))
    prep = ''.join(f'<li>{e(x)}</li>' for x in tour['preparation'] + ['CCCD/Hộ chiếu bản gốc'])
    accordions = [
        ('backpack', 'Bạn cần chuẩn bị gì', f'<ul class="list-disc pl-5 space-y-1.5">{prep}</ul>'),
        ('map-pin', 'Điểm đón và nhóm Zalo đoàn', f'''
      <ul class="space-y-2">
        <li><strong>Điểm đón:</strong> {e(tour['pickupPoint'])}.</li>
        <li>Trước ngày đi 2 – 4 ngày, bạn được mời vào nhóm Zalo riêng của đoàn. Leader cập nhật biển số xe, số tài xế, thời tiết và trang phục ở đó.</li>
      </ul>'''),
        ('users', 'Số khách tối thiểu để khởi hành', f'''
      <p><strong>{e(tour['minPax'])}</strong> là đoàn chắc chắn khởi hành. Lịch chạy: {e(tour['departureFrequency'])}.</p>
      <p class="mt-2">Lịch trình có thể thay đổi khi thời tiết xấu, vì lý do an toàn hoặc theo thể lực thực tế của đoàn.</p>'''),
    ] + POLICY_ITEMS
    acc_html = ''.join(f'''
            <details class="group border-b border-gray-100 last:border-0">
              <summary class="flex cursor-pointer list-none items-center justify-between gap-4 py-4 font-semibold text-gray-900 hover:text-forest">
                <span class="flex items-center gap-2.5"><i data-lucide="{ic}" class="w-4 h-4 text-forest"></i>{e(t)}</span>
                <i data-lucide="chevron-down" class="w-4 h-4 transition-transform group-open:rotate-180"></i>
              </summary>
              <div class="pb-5 pl-6 text-gray-600 leading-relaxed">{body}</div>
            </details>''' for ic, t, body in accordions)

    images = ''
    if len(gallery) >= 2:
        thumbs = ''.join(f'''
          <button type="button" data-lightbox="{e(asset(g['url']))}" data-caption="{e(g.get('caption', ''))}" class="group relative overflow-hidden rounded-2xl aspect-[4/3] bg-gray-100 {'sm:col-span-2 sm:row-span-2 sm:aspect-auto' if i == 0 else ''}">
            <img src="{e(asset(g['url']))}" alt="{e(g.get('caption') or tour['title'])}" loading="lazy" class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"/>
            <span class="absolute inset-x-0 bottom-0 p-3 text-left text-xs text-white bg-gradient-to-t from-black/70 to-transparent">{e(g.get('caption', ''))}</span>
          </button>''' for i, g in enumerate(gallery))
        images = f'''
    <section id="images" class="scroll-mt-28 bg-white py-14 sm:py-20">
      <div class="max-w-6xl mx-auto px-4 sm:px-6">
        <h2 class="font-display text-2xl sm:text-3xl font-extrabold text-ink">Ảnh thực tế cung đường</h2>
        <p class="mt-1 text-gray-600">Bấm vào ảnh để xem cỡ lớn.</p>
        <div class="mt-6 grid grid-cols-2 sm:grid-cols-4 gap-3">{thumbs}</div>
      </div>
    </section>
    <dialog id="lightbox" class="backdrop:bg-black/85 bg-transparent p-0 max-w-[min(96vw,1200px)]" aria-label="Xem ảnh cỡ lớn">
      <div class="relative flex flex-col items-center">
        <form method="dialog"><button class="absolute -top-2 -right-2 z-10 w-10 h-10 rounded-full bg-black/75 hover:bg-black text-white text-2xl leading-none flex items-center justify-center cursor-pointer" aria-label="Đóng">×</button></form>
        <div class="relative flex items-center">
          <button type="button" data-lb-prev aria-label="Ảnh trước" class="absolute left-2 z-10 w-10 h-10 rounded-full bg-black/60 hover:bg-black/85 text-white flex items-center justify-center cursor-pointer"><i data-lucide="chevron-left" class="w-5 h-5"></i></button>
          <img src="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7" alt="" class="max-h-[82vh] w-auto rounded-xl shadow-2xl"/>
          <button type="button" data-lb-next aria-label="Ảnh tiếp theo" class="absolute right-2 z-10 w-10 h-10 rounded-full bg-black/60 hover:bg-black/85 text-white flex items-center justify-center cursor-pointer"><i data-lucide="chevron-right" class="w-5 h-5"></i></button>
        </div>
        <p class="mt-3 text-center text-sm text-white/95 font-medium"></p>
        <span data-lb-count class="mt-1 text-xs text-white/70 tabular-nums"></span>
      </div>
    </dialog>'''

    highlights = ''.join(f'<li class="flex gap-2.5"><i data-lucide="sparkles" class="w-4 h-4 mt-1 shrink-0 text-amber-500"></i><span>{e(h)}</span></li>' for h in tour['highlights'])
    nav_html = ''.join(f'<a href="#{i}" data-spy="{i}" class="shrink-0 px-3 py-2 rounded-full text-sm font-semibold text-gray-600 hover:text-forest aria-[current=true]:bg-forest aria-[current=true]:text-white">{lb}</a>' for i, lb in nav)
    related = ''.join(related_card(t) for t in related_tours(tour, tours))

    return f'''<!DOCTYPE html>
<html lang="vi" class="scroll-smooth">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{e(tour['title'])} | {BRAND}</title>
  <meta name="description" content="{e(meta_desc)}" />
  <link rel="canonical" href="{url}" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="{BRAND}" />
  <meta property="og:title" content="{e(tour['title'])} | Giá {price}" />
  <meta property="og:description" content="{e(meta_desc)}" />
  <meta property="og:url" content="{url}" />
  <meta property="og:image" content="{e(image_abs)}" />
  <meta property="og:image:alt" content="{e(tour['title'])}" />
  <meta name="twitter:card" content="summary_large_image" />
  <link rel="preload" as="image" href="{e(asset(tour['image']))}" />
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='%231E4D3B'><path d='M4 20L12 6L17 14L20 9L24 20H4Z'/></svg>" />
  {json_ld(tour, url, image_abs)}
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:ital,wght@0,400;0,500;0,600;0,700;0,800;1,400&family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700;12..96,800&family=JetBrains+Mono:wght@500;600;700&display=swap" />
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {{ theme: {{ extend: {{
      colors: {{
        forest: {{ DEFAULT: '#1E4D3B', dark: '#15382B', light: '#2A6A52' }},
        pine: {{ DEFAULT: '#102820', deep: '#0A1B15' }},
        mint: {{ soft: '#E7F2EC', border: '#C5DFD0' }},
        paper: '#F4F7F5',
        cream: '#F4F7F5',
        hairline: '#DDE5E0',
        ink: {{ DEFAULT: '#141B18', secondary: '#48534E' }}
      }},
      fontFamily: {{
        display: ['"Bricolage Grotesque"', '"Be Vietnam Pro"', 'system-ui', 'sans-serif'],
        sans: ['"Be Vietnam Pro"', 'system-ui', 'sans-serif'],
        mono: ['"JetBrains Mono"', 'ui-monospace', 'monospace']
      }}
    }} }} }}
  </script>
  <script src="https://unpkg.com/lucide@1.93.0/dist/umd/lucide.min.js"></script>
  <link rel="stylesheet" href="../assets/css/style.css" />
  <link rel="stylesheet" href="../assets/css/tour-page.css" />
</head>
<body class="bg-paper text-ink antialiased pb-24 lg:pb-0">

  <header class="sticky top-0 z-40 bg-paper/95 backdrop-blur-md border-b border-hairline">
    <div class="max-w-6xl mx-auto px-4 sm:px-6 h-16 flex items-center gap-4">
      <a href="../index.html" class="flex items-center gap-2 shrink-0 text-forest font-extrabold" aria-label="{BRAND} - Trang chủ">
        <svg class="w-8 h-8" viewBox="0 0 32 32" fill="none"><path d="M4 26L12 10L17 18L21 11L28 26H4Z" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/><circle cx="23" cy="8" r="2.5" fill="currentColor"/></svg>
        <span class="hidden sm:inline font-display tracking-tight">ĐI CÙNG GIÓ</span>
      </a>
      <nav aria-label="Mục trong trang" class="flex-1 min-w-0 flex items-center gap-1 overflow-x-auto no-scrollbar">{nav_html}</nav>
      <div class="flex items-center gap-2 shrink-0">
        <button type="button" data-wishlist-id="{tour['id']}" aria-label="Lưu tour yêu thích" aria-pressed="false" class="w-9 h-9 rounded-full border border-gray-200 bg-white text-gray-600 hover:text-rose-500 hover:border-rose-200 flex items-center justify-center transition-colors cursor-pointer" title="Lưu tour quan tâm">
          <i data-lucide="heart" class="w-4 h-4"></i>
        </button>
        <button type="button" data-share aria-label="Chia sẻ cung đường này" class="w-9 h-9 rounded-full border border-gray-200 bg-white text-gray-600 hover:text-forest hover:border-forest/40 flex items-center justify-center transition-colors cursor-pointer" title="Sao chép link chia sẻ">
          <i data-lucide="share-2" class="w-4 h-4"></i>
        </button>
        <a href="#booking" class="hidden lg:inline-flex rounded-full bg-forest px-5 py-2.5 text-sm font-bold text-white hover:bg-forest-dark transition-colors">Đăng ký</a>
      </div>
    </div>
  </header>

  <main>
    <section id="home" class="dark-surface relative isolate flex min-h-[82svh] max-h-[840px] items-end overflow-hidden bg-pine text-white scroll-mt-16">
      <img src="{e(asset(tour['image']))}" alt="{e(tour['title'])}" fetchpriority="high" class="absolute inset-0 -z-10 h-full w-full object-cover ken-burns"/>
      <div class="absolute inset-0 -z-10 bg-gradient-to-t from-[#0A1B15]/95 via-[#0A1B15]/70 to-[#0A1B15]/35"></div>
      <div class="absolute inset-0 -z-10 bg-gradient-to-r from-[#0A1B15]/75 via-[#0A1B15]/35 to-transparent"></div>
      <div class="w-full max-w-6xl mx-auto px-4 sm:px-6 pb-12 pt-28">
        <nav aria-label="Breadcrumb" class="text-sm text-white/75">
          <a href="../index.html" class="hover:text-white">Trang chủ</a> <span class="mx-1">/</span>
          <a href="../index.html#tours-section" class="hover:text-white">Tour</a> <span class="mx-1">/</span>
          <span class="text-white">{e(tour['code'])}</span>
        </nav>
        <span class="mt-4 inline-block rounded-full bg-amber-400 px-3 py-1 text-xs font-bold text-gray-900">{e(tour['badge'])}</span>
        <h1 class="font-display mt-3 text-3xl sm:text-5xl lg:text-[54px] font-extrabold leading-[1.08] max-w-3xl">{e(tour['title'])}</h1>
        <p class="mt-3 max-w-2xl text-base sm:text-lg text-white/85">{e(tour['shortSummary'])}</p>
        <p class="mt-2 flex items-center gap-1.5 text-sm text-emerald-200"><i data-lucide="map-pin" class="w-4 h-4"></i>{e(tour['location'])}</p>
        <div class="mt-7 grid grid-cols-2 sm:grid-cols-5 gap-2.5 max-w-4xl">{stats_html}
        </div>
        <div class="mt-7 flex flex-col sm:flex-row gap-3">
          <a href="#booking" class="rounded-full bg-amber-400 px-8 py-4 text-center font-bold text-gray-900 shadow-lg transition hover:-translate-y-0.5 hover:bg-amber-300">Đăng ký giữ chỗ</a>
          <a href="https://zalo.me/{HOTLINE}" target="_blank" rel="noopener" class="rounded-full bg-white/10 ring-1 ring-white/30 backdrop-blur px-8 py-4 text-center font-semibold hover:bg-white/20">Hỏi nhanh qua Zalo</a>
        </div>
      </div>
    </section>

    <div class="max-w-6xl mx-auto px-4 sm:px-6 pt-12 grid lg:grid-cols-[minmax(0,1fr)_360px] gap-10">
      <div class="min-w-0">
        <section id="route" class="scroll-mt-28 pb-12">
          <div class="flex items-end justify-between gap-4">
            <div>
              <h2 class="font-display text-2xl sm:text-3xl font-extrabold text-ink">Cung đường</h2>
              <p class="mt-1 text-gray-600">{e(tour['trekDistance'])} • Độ khó {tour['difficultyLevel']}/5 ({e(tour['difficultyText'])})</p>
            </div>
            <div class="shrink-0 whitespace-nowrap">{replay}</div>
          </div>
          {route_body}
        </section>

        <section id="about" class="scroll-mt-28 pb-12">
          <h2 class="font-display text-2xl sm:text-3xl font-extrabold text-ink">Giới thiệu</h2>
          <p class="mt-4 text-gray-700 leading-relaxed text-[17px] max-w-[60ch]">{e(tour['description'])}</p>
          <p class="mt-3 text-gray-600 leading-relaxed max-w-[60ch]">{e(tour['routeMap'])}</p>
          <ul class="mt-5 space-y-2.5 text-gray-700">{highlights}</ul>
          <aside class="mt-7 rounded-3xl ring-1 ring-forest/15 bg-white p-5 sm:p-6 shadow-sm">
            <h3 class="flex items-center gap-2 font-bold text-gray-900"><i data-lucide="book-open" class="w-4 h-4 text-forest"></i>Câu chuyện địa danh</h3>
            <p class="mt-2 text-gray-600 leading-relaxed">{e(tour['historyStory'])}</p>
          </aside>
        </section>

        <section id="schedule" class="scroll-mt-28 pb-12">
          <h2 class="font-display text-2xl sm:text-3xl font-extrabold text-ink">Lịch trình</h2>
          <p class="mt-1 text-gray-600">{e(tour['duration'])} • Điểm đón: {e(tour['pickupPoint'])}</p>
          <ol class="mt-6">{timeline}
          </ol>
        </section>

        <section id="notice" class="scroll-mt-28 pb-12">
          <h2 class="font-display text-2xl sm:text-3xl font-extrabold text-ink">Chi phí và lưu ý</h2>
          <div class="mt-5 rounded-3xl bg-white p-5 sm:p-6 shadow-sm ring-1 ring-gray-100 grid gap-6 {'md:grid-cols-[3fr_2fr]' if excluded else ''}">
            <div>
              <h3 class="font-bold text-gray-900">Giá tour đã gồm</h3>
              <ul class="mt-3 space-y-2 text-gray-700">{included}</ul>
            </div>
            {f'<div class="md:border-l md:border-gray-100 md:pl-6"><h3 class="font-bold text-gray-900">Chưa gồm</h3><ul class="mt-3 space-y-2 text-gray-700">{excluded}</ul></div>' if excluded else ''}
          </div>
          <div class="mt-4 rounded-3xl bg-white px-5 sm:px-6 shadow-sm ring-1 ring-gray-100">{acc_html}
          </div>
        </section>
      </div>

      <aside id="booking" aria-label="Đăng ký tour" class="scroll-mt-24 pb-12 lg:sticky lg:top-24 lg:self-start">
        <div class="rounded-3xl bg-white border border-hairline shadow-sm overflow-hidden">
          <div class="bg-pine text-white p-6">
            <p class="text-sm text-white/75">Giá tour</p>
            <p class="font-mono-tech text-3xl font-extrabold">{price}<span class="font-sans text-sm font-medium text-emerald-200/85"> / người</span></p>
            <p class="mt-1 text-sm text-emerald-100">{e(tour['minPax'])} • {e(tour['departureFrequency'])}</p>
          </div>
          <form id="booking-form" class="p-5 space-y-4" novalidate data-tour="{e(tour['title'])}" data-price="{tour['priceNum']}" data-dates='{e(upcoming)}'>
            <h2 class="font-extrabold text-gray-900 text-lg">Để lại số, leader gọi tư vấn lịch đi</h2>
            <div>
              <label for="bk-date" class="text-sm font-semibold text-gray-700">Ngày muốn đi</label>
              <input id="bk-date" name="date" type="date" required class="mt-1 w-full rounded-xl border-gray-200 border px-3 py-2.5 focus:border-forest focus:ring-forest"/>
              <div id="bk-date-chips" class="mt-2 flex flex-wrap gap-1.5"></div>
            </div>
            <div class="grid grid-cols-[128px_1fr] gap-3">
              <div>
                <label for="bk-pax" class="text-sm font-semibold text-gray-700">Số khách</label>
                <div class="mt-1 flex items-center rounded-xl border border-hairline overflow-hidden bg-paper/50">
                  <button type="button" data-pax-step="-1" aria-label="Giảm 1 khách" class="w-9 h-10 flex items-center justify-center text-gray-600 hover:bg-gray-100 font-bold cursor-pointer">−</button>
                  <input id="bk-pax" name="pax" type="number" min="1" max="40" value="1" required class="w-full text-center font-bold text-gray-900 border-x border-gray-200 py-2 focus:outline-none tabular-nums"/>
                  <button type="button" data-pax-step="1" aria-label="Tăng 1 khách" class="w-9 h-10 flex items-center justify-center text-gray-600 hover:bg-gray-100 font-bold cursor-pointer">+</button>
                </div>
              </div>
              <div>
                <label for="bk-phone" class="text-sm font-semibold text-gray-700">Số điện thoại (Zalo)</label>
                <input id="bk-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required pattern="(\\+84|0)[0-9 .]{{8,12}}" placeholder="09xx xxx xxx" class="mt-1 w-full rounded-xl border-gray-200 border px-3 py-2.5 placeholder:text-gray-500"/>
              </div>
            </div>
            <div>
              <label for="bk-name" class="text-sm font-semibold text-gray-700">Họ tên</label>
              <input id="bk-name" name="name" type="text" autocomplete="name" required class="mt-1 w-full rounded-xl border-gray-200 border px-3 py-2.5"/>
            </div>
            <p class="flex justify-between text-sm"><span class="text-gray-500">Tạm tính</span><strong id="bk-total" class="text-forest tabular-nums">{price}</strong></p>
            <p id="bk-error" class="hidden text-sm text-rose-600" role="alert"></p>
            <button type="submit" class="w-full rounded-full bg-forest py-3.5 font-bold text-white hover:bg-forest-dark">Gửi yêu cầu tư vấn</button>
            <p class="text-xs text-gray-500 flex gap-1.5"><i data-lucide="shield-check" class="w-4 h-4 shrink-0 text-forest"></i>Chưa mất phí khi gửi. Leader gọi lại xác nhận lịch và chi phí trước khi bạn thanh toán.</p>
          </form>
          <div id="booking-done" class="hidden p-5 space-y-3" aria-live="polite"></div>
          <div class="grid grid-cols-2 border-t border-gray-100">
            <a href="https://zalo.me/{HOTLINE}" target="_blank" rel="noopener" class="py-3 text-center text-sm font-bold text-[#0068FF] hover:bg-blue-50">Nhắn Zalo</a>
            <a href="tel:{HOTLINE}" class="py-3 text-center text-sm font-bold text-forest border-l border-gray-100 hover:bg-mint-soft">{HOTLINE_TXT}</a>
          </div>
        </div>
      </aside>
    </div>
{images}
    <section id="related" class="scroll-mt-28 bg-paper border-t border-hairline py-16 sm:py-20">
      <div class="max-w-6xl mx-auto px-4 sm:px-6">
        <h2 class="font-display text-2xl sm:text-3xl font-extrabold text-ink">Các cung đường tương tự</h2>
        <div class="mt-6 flex sm:grid sm:grid-cols-2 lg:grid-cols-3 gap-4 overflow-x-auto sm:overflow-visible snap-x snap-mandatory no-scrollbar pb-2">{related}
        </div>
      </div>
    </section>
  </main>

  <footer class="dark-surface bg-pine-deep text-stone-300">
    <div class="max-w-6xl mx-auto px-4 sm:px-6 py-12 grid sm:grid-cols-3 gap-8 text-sm">
      <div>
        <p class="text-lg font-extrabold text-white">{BRAND}</p>
        <p class="mt-2">Khám phá thiên nhiên, chinh phục mọi giới hạn.</p>
      </div>
      <div>
        <h2 class="font-bold text-white">Liên hệ</h2>
        <ul class="mt-2 space-y-1.5">
          <li><a href="tel:{HOTLINE}" class="hover:text-white">Hotline {HOTLINE_TXT}</a></li>
          <li><a href="https://zalo.me/{HOTLINE}" target="_blank" rel="noopener" class="hover:text-white">Zalo {HOTLINE_TXT}</a></li>
          <li>{ADDRESS}</li>
        </ul>
      </div>
      <div>
        <h2 class="font-bold text-white">Khám phá</h2>
        <ul class="mt-2 space-y-1.5">
          <li><a href="../index.html#tours-section" class="hover:text-white">Tất cả tour</a></li>
          <li><a href="../index.html#schedule-section" class="hover:text-white">Lịch khởi hành</a></li>
          <li><a href="../index.html#contact-section" class="hover:text-white">Liên hệ</a></li>
        </ul>
      </div>
    </div>
  </footer>

  <div class="fixed inset-x-0 bottom-0 z-40 bg-white/95 border-t border-hairline px-4 py-3 shadow-[0_-8px_24px_-12px_rgba(16,40,32,0.2)] backdrop-blur-md lg:hidden">
    <div class="mx-auto flex max-w-xl items-center gap-4">
      <div class="min-w-0">
        <p class="text-xs text-gray-500">Giá tour</p>
        <p class="font-extrabold text-forest text-lg leading-tight tabular-nums">{price}</p>
      </div>
      <a href="#booking" class="ml-auto rounded-full bg-forest px-6 py-3 font-bold text-white">Đăng ký giữ chỗ</a>
    </div>
  </div>

  <button id="tour-back-to-top" type="button" aria-label="Cuộn lên đầu trang" title="Lên đầu trang" class="fixed right-5 bottom-24 lg:bottom-8 z-40 w-11 h-11 rounded-full bg-forest text-white shadow-xl flex items-center justify-center hover:bg-forest-dark cursor-pointer">
    <i data-lucide="chevron-up" class="w-5 h-5"></i>
  </button>

  <script src="../assets/js/departures.js"></script>
  <script src="../assets/js/tour-page.js"></script>
</body>
</html>
'''


def sitemap(tours):
    urls = [SITE] + [f'{SITE}tours/{t["slug"]}.html' for t in tours]
    body = ''.join(f'  <url><loc>{u}</loc></url>\n' for u in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}</urlset>\n'


def main():
    tours = json.loads((ROOT / 'scripts/parsed_tours.json').read_text(encoding='utf-8'))
    missing = [t['id'] for t in tours if not t.get('slug')]
    if missing:
        sys.exit(f'Tour thiếu "slug" trong parsed_tours.json: {missing}')
    slugs = [t['slug'] for t in tours]
    if len(set(slugs)) != len(slugs):
        sys.exit('Trùng slug trong parsed_tours.json')
    out = ROOT / 'tours'
    out.mkdir(exist_ok=True)
    for t in tours:
        (out / f'{t["slug"]}.html').write_text(build_page(t, tours), encoding='utf-8', newline='\n')
    (ROOT / 'sitemap.xml').write_text(sitemap(tours), encoding='utf-8', newline='\n')
    print(f'Built {len(tours)} tour pages in tours/ and sitemap.xml')


if __name__ == '__main__':
    main()
