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
        if q['kind'] == 'camp' and camps:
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
            bands.append(f'<line x1="{X(acc):.1f}" x2="{X(acc):.1f}" y1="24" y2="{H}" stroke="#1E4D3B" stroke-opacity=".24" stroke-dasharray="4 6" vector-effect="non-scaling-stroke"/>')
        acc += d['km']

    marks = []
    for q, h in zip(pts, v):
        left, top = X(q['x']) / W * 100, Y(f(q['x'])) / H * 100
        cls = {'summit': 'bg-amber-400 text-pine ring-amber-100', 'camp': 'bg-white text-forest ring-forest/25 border-2 border-forest'}.get(q['kind'], 'bg-forest text-white ring-white')
        marks.append(f'<button type="button" data-wp="{q["n"]}" data-wp-name="{e(q["name"])}" data-wp-alt="{vnd(q["alt"])[:-1] + " m" if q["alt"] else ""}" class="route-mark absolute w-6 h-6 -ml-3 -mt-3 rounded-full ring-4 {cls} text-[11px] font-bold flex items-center justify-center tabular-nums" style="left:{left:.2f}%;top:{top:.2f}%" title="{e(q["name"])}" aria-label="Mốc {q["n"]}: {e(q["name"])}">{q["n"]}</button>')
        if q['kind'] == 'summit':
            align = '-translate-x-full' if left > 82 else ('' if left < 18 else '-translate-x-1/2')
            marks.append(f'<span class="absolute {align} -mt-12 whitespace-nowrap rounded-md bg-pine text-white px-2.5 py-1 text-xs font-bold tabular-nums" style="left:{left:.2f}%;top:{top:.2f}%">{vnd(summit)[:-1]} m</span>')

    return f'''<div class="relative">
              <svg viewBox="0 0 {W} {H}" preserveAspectRatio="none" class="w-full h-44 sm:h-auto block" role="img" aria-label="Biểu đồ mô phỏng độ cao cung đường {e(title)}">
                <defs>
                  <linearGradient id="elev-fill" x1="0" x2="0" y1="0" y2="1">
                    <stop offset="0" stop-color="#1E4D3B" stop-opacity=".28"/>
                    <stop offset="1" stop-color="#1E4D3B" stop-opacity=".02"/>
                  </linearGradient>
                </defs>
                {''.join(bands)}
                <path d="{area}" fill="url(#elev-fill)"/>
                <path id="elev-line" d="{line}" fill="none" stroke="#1E4D3B" stroke-width="3" vector-effect="non-scaling-stroke" stroke-linejoin="round" stroke-linecap="round" pathLength="1" stroke-dasharray="1">
                  <animate id="elev-draw" attributeName="stroke-dashoffset" from="1" to="0" dur="3.2s" begin="indefinite" fill="freeze" calcMode="spline" keySplines=".4 0 .2 1" keyTimes="0;1"/>
                </path>
                <circle r="7" fill="#fff" stroke="#F59E0B" stroke-width="3.5" visibility="hidden">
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
            badge = {'summit': 'bg-amber-400 text-pine', 'camp': 'bg-white text-forest border-2 border-forest'}.get(q['kind'], 'bg-forest text-white')
            tag = 'Điểm chính' if q['kind'] == 'summit' and not r['summit'] else kind_tag(q['kind'], q['name'])
            meta = ' · '.join(x for x in (tag, f'{vnd(q["alt"])[:-1]} m' if q['alt'] else '') if x)
            items.append(f'''<li data-wp="{q["n"]}" class="route-wp-item flex gap-2"><span class="mt-0.5 w-5 h-5 shrink-0 rounded-full {badge} text-[11px] font-bold flex items-center justify-center tabular-nums">{q["n"]}</span><span class="min-w-0"><span class="block font-semibold text-ink leading-snug">{e(q["name"])}</span>{f'<span class="block text-xs text-ink-secondary tabular-nums">{e(meta)}</span>' if meta else ''}</span></li>''')
        km = f' · {"~" if d["est"] else ""}{round(d["km"]) if d["est"] else d["km"]:g} km'.replace('.', ',') if d['km'] else ''
        single = len(days) == 1
        out.append(f'''<div class="min-w-0 px-2 sm:px-3 {'' if i == 0 else 'border-l border-dashed border-hairline'}">
                <p class="text-xs font-bold uppercase tracking-wider text-forest tabular-nums">{e(d["day"])}{km}</p>
                <ol class="mt-2.5 {'grid grid-cols-2 sm:grid-cols-3 gap-x-4 gap-y-3' if single else 'space-y-2.5'} text-sm">{''.join(items)}</ol>
              </div>''')
    return f'<div class="grid mt-4" style="grid-template-columns:{cols}">{"".join(out)}</div>'


def route_strip(tour, r):
    """Flat hairline-divided route summary strip (zero floating icon-circle cards)."""
    first = tour['itinerary'][0]['day']
    night = re.match(r'^(Ngày|Đêm)\s*0\b', first, re.I)
    late = re.match(r'(\d{1,2})[:h]', first)
    late = late and int(late.group(1)) >= 18
    legs = []
    if tour['routeSteps'][0] == 'Hà Nội':
        legs.append(('bus', f'Hà Nội → {r["from"]}', 'Xe giường nằm đi đêm' if night else ('Xe ô tô đi đêm' if late else 'Xe ô tô')))
    dist, extra, note = re.match(r'(?:Khoảng\s*)?(.*?km)\s*(?:trek\s*)?(.*?)\s*(?:\((.*)\))?$', tour['trekDistance']).groups()
    note = note or extra.lstrip('+ ')
    days_txt = f'{len(r["days"])} ngày đi bộ' if len(r['days']) > 1 else 'Đi bộ trong ngày'
    legs.append(('footprints', f'Trek {dist}', ' · '.join(x for x in (note, days_txt) if x)))
    if legs[0][0] == 'bus':
        legs.append(('flag', 'Về Hà Nội', 'Cùng xe của đoàn'))
    cols = f'sm:grid-cols-{len(legs)}'
    cells = ''.join(
        f'''<div class="flex items-start gap-2.5 sm:px-4 first:sm:pl-0 last:sm:pr-0">
              <i data-lucide="{ic}" class="w-4 h-4 text-forest shrink-0 mt-0.5"></i>
              <div class="min-w-0">
                <span class="block text-sm font-bold text-ink">{e(t)}</span>
                <span class="block text-xs text-ink-secondary mt-0.5">{e(s)}</span>
              </div>
            </div>'''
        for ic, t, s in legs
    )
    return f'<div class="mt-5 border-y border-hairline py-4 grid grid-cols-1 {cols} gap-4 sm:gap-0 sm:divide-x divide-hairline">{cells}</div>'


# --------------------------------------------------------------------------
# Page sections
# --------------------------------------------------------------------------
POLICY_ITEMS = [
    ('rotate-ccw', 'Hoàn và huỷ tour', '''
      <ul class="space-y-2">
        <li><strong class="text-ink">Huỷ trước 10 ngày:</strong> hoàn 100% chi phí đã thanh toán hoặc đặt cọc.</li>
        <li><strong class="text-ink">Huỷ từ 5 – 10 ngày:</strong> bảo lưu suất đi sang tour khác trong vòng 45 ngày.</li>
        <li><strong class="text-ink">Huỷ dưới 5 ngày:</strong> không hoàn, không bảo lưu (xe, porter, lán nghỉ và thực phẩm đã thanh toán cố định).</li>
        <li class="text-ink-secondary">Tour mùa vụ ngắn ngày (như Cúc Phương mùa bướm): huỷ trước 15 ngày hoàn 100%, 5 – 10 ngày bảo lưu 45 ngày, dưới 5 ngày không hoàn.</li>
      </ul>'''),
    ('users', 'Giá trẻ em và phụ thu', '''
      <ul class="space-y-2">
        <li><strong class="text-ink">Trẻ em 5 – 9 tuổi:</strong> 75% giá tour người lớn (suất ăn và chỗ ngồi riêng).</li>
        <li><strong class="text-ink">Khách quốc tịch nước ngoài:</strong> phụ thu 200.000đ/khách (khai báo an ninh, giấy phép biên phòng vùng cao).</li>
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
    off = 'bg-white/25' if light else 'bg-hairline'
    bars = ''.join(f'<span class="h-3 w-[5px] rounded-sm {on if i < level else off}"></span>' for i in range(5))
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
    """Borderless editorial entry matching the homepage (zero floating photo badges or card boxes)."""
    short_dist = re.sub(r'^Khoảng\s*', '', t['trekDistance']).split('(')[0].strip()
    meta = ' · '.join(x for x in (t['location'], t['altitude'], short_dist) if x)
    return f'''
        <a href="{e(t['slug'])}.html" class="expedition-entry group snap-start shrink-0 w-[82%] sm:w-auto flex flex-col">
          <div class="relative aspect-[4/3] rounded-lg overflow-hidden bg-pine">
            <img src="{e(asset(t['image']))}" alt="{e(t['title'])}" loading="lazy" class="expedition-entry-img w-full h-full object-cover"/>
          </div>
          <div class="pt-4 flex flex-col flex-1">
            <p class="text-xs text-ink-secondary truncate tabular-nums">{e(meta)}</p>
            <h3 class="font-display text-lg font-bold text-ink leading-snug mt-1.5 line-clamp-2 group-hover:text-forest transition-colors">{e(t['title'])}</h3>
            <p class="mt-2 text-sm text-ink-secondary line-clamp-2 leading-relaxed">{e(t['shortSummary'])}</p>
            <div class="mt-auto pt-4">
              <div class="border-t border-hairline pt-3.5 flex items-center justify-between">
                <span class="font-extrabold text-forest tabular-nums">{vnd(t['priceNum'])}</span>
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
    return re.sub(r'\b(\d{1,2}[:h]\d{2})\b', r'<strong class="text-forest tabular-nums">\1</strong>', e(text))


def split_duration(text):
    """Split 'Trong ngày (đi đêm)' -> ('Trong ngày', 'Đi đêm')."""
    m = re.match(r'^(.+?)\s*\((.+?)\)\s*$', (text or '').strip())
    if m:
        sub = m.group(2).strip()
        return m.group(1).strip(), sub[0].upper() + sub[1:] if sub else ''
    return (text or '').strip(), ''


def split_distance(text):
    """Split distance into a crisp primary measure + optional secondary terrain note."""
    s = re.sub(r'^Khoảng\s*', '', (text or '').strip(), flags=re.I)
    m = re.match(r'^(.+?)\s*\((.+?)\)\s*$', s)
    if m:
        return m.group(1).strip(), m.group(2).strip()
    m = re.match(r'^(\d+(?:[.,]\d+)?(?:\s*[–-]\s*\d+(?:[.,]\d+)?)?\s*km)\s+(.+)$', s, re.I)
    if m:
        main = m.group(1).strip()
        rest = re.sub(r'^trek\s*\+\s*', 'Trek & ', m.group(2).strip(), flags=re.I)
        rest = rest[0].upper() + rest[1:] if rest else ''
        return main, rest
    return s, ''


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

    # Clean hairline-topped specification strip directly on hero scrim (zero awkward mid-phrase wraps)
    dur_main, dur_sub = split_duration(tour['duration'])
    dist_main, dist_sub = split_distance(tour['trekDistance'])
    stats = [
        ('Độ cao', e(tour['altitude']), ''),
        ('Thời gian', e(dur_main), e(dur_sub)),
        ('Quãng đường', e(dist_main), e(dist_sub)),
        ('Độ khó', f"{difficulty_bars(tour['difficultyLevel'], light=True)} <span class=\"ml-1.5\">{tour['difficultyLevel']}/5</span>", ''),
        ('Giá / người', price, ''),
    ]
    stats_html = ''.join(f'''
            <div class="{'col-span-2 sm:col-span-1 pt-2.5 sm:pt-0 border-t sm:border-t-0 border-white/15' if idx == 4 else ''}">
              <dt class="text-xs font-medium text-white/75">{lb}</dt>
              <dd class="mt-1 text-base sm:text-lg font-bold text-white flex items-center whitespace-nowrap tabular-nums leading-snug">{val}</dd>
              {f'<dd class="mt-0.5 text-xs text-white/75 leading-snug">{sub}</dd>' if sub else ''}
            </div>''' for idx, (lb, val, sub) in enumerate(stats))

    replay = ''
    if r:
        route_body = route_strip(tour, r) + '''
          <div class="mt-6 rounded-lg bg-white p-4 sm:p-6 border border-hairline" data-chart>''' + (chart_html(r, tour['title']) if p else '') + route_columns(r) + f'''
            <p class="mt-5 pt-4 border-t border-hairline text-xs text-ink-secondary">{'Di chuột hoặc chạm vào từng mốc số để đối chiếu trên biểu đồ. Độ cao ghi số là số liệu thật; dáng đường giữa các mốc là mô phỏng.' if p else 'Đi theo thứ tự số. Cung đường chi tiết leader phổ biến trước giờ xuất phát.'}</p>
          </div>'''
        if p:
            replay = '''<button type="button" data-replay class="inline-flex items-center gap-1.5 rounded-md border border-hairline bg-white px-3 py-1.5 text-xs font-semibold text-ink hover:border-forest hover:text-forest cursor-pointer"><i data-lucide="rotate-ccw" class="w-3.5 h-3.5"></i> Chạy lại</button>'''
    else:
        steps = ''.join(
            f'<li class="flex items-start gap-3"><span class="mt-0.5 w-6 h-6 shrink-0 rounded-full bg-forest text-white text-xs font-bold flex items-center justify-center tabular-nums">{i + 1}</span><span class="text-ink-secondary">{e(s)}</span></li>'
            for i, s in enumerate(tour['routeSteps']))
        route_body = f'''
          <div class="mt-5 border-y border-hairline py-6">
            <ol class="grid sm:grid-cols-2 gap-3.5 text-sm">{steps}</ol>
          </div>'''

    timeline = ''.join(f'''
            <li class="relative pl-9 pb-8 last:pb-0">
              <span class="absolute left-0 top-1 w-5 h-5 rounded-full border-2 border-forest bg-paper flex items-center justify-center"><span class="w-2 h-2 rounded-full bg-forest"></span></span>
              <span class="absolute left-[9px] top-6 bottom-0 w-px bg-hairline last:hidden"></span>
              <p class="text-xs font-bold uppercase tracking-wider text-forest tabular-nums">{e(d['day'])}</p>
              <h3 class="mt-0.5 font-display font-bold text-ink text-lg">{e(d['title'])}</h3>
              <p class="mt-1.5 text-ink-secondary leading-relaxed">{mark_times(d['desc'])}</p>
            </li>''' for i, d in enumerate(tour['itinerary']))

    included = ''.join(f'<li class="flex gap-2.5"><i data-lucide="check" class="w-4 h-4 mt-1 shrink-0 text-forest"></i><span>{e(x)}</span></li>' for x in tour['included'])
    excluded = ''.join(f'<li class="flex gap-2.5"><i data-lucide="x" class="w-4 h-4 mt-1 shrink-0 text-rose-700"></i><span>{e(x)}</span></li>' for x in tour.get('excluded', []))
    prep = ''.join(f'<li>{e(x)}</li>' for x in tour['preparation'] + ['CCCD/Hộ chiếu bản gốc'])
    accordions = [
        ('backpack', 'Bạn cần chuẩn bị gì', f'<ul class="list-disc pl-5 space-y-1.5">{prep}</ul>'),
        ('map-pin', 'Điểm đón và nhóm Zalo đoàn', f'''
      <ul class="space-y-2">
        <li><strong class="text-ink">Điểm đón:</strong> {e(tour['pickupPoint'])}.</li>
        <li>Trước ngày đi 2 – 4 ngày, bạn được mời vào nhóm Zalo riêng của đoàn. Leader cập nhật biển số xe, số tài xế, thời tiết và trang phục ở đó.</li>
      </ul>'''),
        ('users', 'Số khách tối thiểu để khởi hành', f'''
      <p><strong class="text-ink">{e(tour['minPax'])}</strong> là đoàn chắc chắn khởi hành. Lịch chạy: {e(tour['departureFrequency'])}.</p>
      <p class="mt-2">Lịch trình có thể thay đổi khi thời tiết xấu, vì lý do an toàn hoặc theo thể lực thực tế của đoàn.</p>'''),
    ] + POLICY_ITEMS
    acc_html = ''.join(f'''
            <details class="group border-b border-hairline">
              <summary class="flex cursor-pointer list-none items-center justify-between gap-4 py-4 font-semibold text-ink hover:text-forest">
                <span class="flex items-center gap-2.5"><i data-lucide="{ic}" class="w-4 h-4 text-forest"></i>{e(t)}</span>
                <i data-lucide="chevron-down" class="w-4 h-4 text-ink-secondary transition-transform group-open:rotate-180"></i>
              </summary>
              <div class="pb-5 pl-6 text-sm text-ink-secondary leading-relaxed">{body}</div>
            </details>''' for ic, t, body in accordions)

    images = ''
    if len(gallery) >= 2:
        thumbs = ''.join(f'''
          <button type="button" data-lightbox="{e(asset(g['url']))}" data-caption="{e(g.get('caption', ''))}" class="group relative overflow-hidden rounded-lg aspect-[4/3] bg-pine {'sm:col-span-2 sm:row-span-2 sm:aspect-auto' if i == 0 else ''}">
            <img src="{e(asset(g['url']))}" alt="{e(g.get('caption') or tour['title'])}" loading="lazy" class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"/>
            <span class="absolute inset-x-0 bottom-0 p-3 text-left text-xs text-white bg-gradient-to-t from-black/75 to-transparent">{e(g.get('caption', ''))}</span>
          </button>''' for i, g in enumerate(gallery))
        images = f'''
    <section id="images" class="scroll-mt-24 bg-white border-t border-hairline py-14 sm:py-20">
      <div class="max-w-6xl mx-auto px-4 sm:px-6">
        <h2 class="font-display text-2xl sm:text-3xl font-extrabold text-ink">Ảnh thực tế cung đường</h2>
        <p class="mt-1 text-sm text-ink-secondary">Bấm vào ảnh để xem cỡ lớn.</p>
        <div class="mt-6 grid grid-cols-2 sm:grid-cols-4 gap-3">{thumbs}</div>
      </div>
    </section>
    <dialog id="lightbox" class="backdrop:bg-black/85 bg-transparent p-0 max-w-[min(96vw,1200px)]" aria-label="Xem ảnh cỡ lớn">
      <div class="relative flex flex-col items-center">
        <form method="dialog"><button class="absolute -top-2 -right-2 z-10 w-10 h-10 rounded-full bg-black/75 hover:bg-black text-white text-2xl leading-none flex items-center justify-center cursor-pointer" aria-label="Đóng">×</button></form>
        <div class="relative flex items-center">
          <button type="button" data-lb-prev aria-label="Ảnh trước" class="absolute left-2 z-10 w-10 h-10 rounded-full bg-black/60 hover:bg-black/85 text-white flex items-center justify-center cursor-pointer"><i data-lucide="chevron-left" class="w-5 h-5"></i></button>
          <img src="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7" alt="" class="max-h-[82vh] w-auto rounded-lg shadow-2xl"/>
          <button type="button" data-lb-next aria-label="Ảnh tiếp theo" class="absolute right-2 z-10 w-10 h-10 rounded-full bg-black/60 hover:bg-black/85 text-white flex items-center justify-center cursor-pointer"><i data-lucide="chevron-right" class="w-5 h-5"></i></button>
        </div>
        <p class="mt-3 text-center text-sm text-white/95 font-medium"></p>
        <span data-lb-count class="mt-1 text-xs text-white/75 tabular-nums"></span>
      </div>
    </dialog>'''

    # Zero sparkles AI icons — clean forest check marks
    highlights = ''.join(f'<li class="flex gap-2.5"><i data-lucide="check" class="w-4 h-4 mt-1 shrink-0 text-forest"></i><span>{e(h)}</span></li>' for h in tour['highlights'])
    # Clean editorial underline tabs matching homepage
    nav_html = ''.join(f'<a href="#{i}" data-spy="{i}" class="cat-tab shrink-0 h-16 inline-flex items-center px-1 text-sm font-semibold">{lb}</a>' for i, lb in nav)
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
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:ital,wght@0,400;0,500;0,600;0,700;0,800;1,400&family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700;12..96,800&display=swap" />
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {{ theme: {{ extend: {{
      colors: {{
        forest: {{ DEFAULT: '#1E4D3B', dark: '#15382B', light: '#2A6A52' }},
        pine: {{ DEFAULT: '#102820', deep: '#0A1B15' }},
        paper: '#F4F7F5',
        hairline: '#D8E1DC',
        ink: {{ DEFAULT: '#141B18', secondary: '#48534E' }}
      }},
      fontFamily: {{
        display: ['"Bricolage Grotesque"', '"Be Vietnam Pro"', 'system-ui', 'sans-serif'],
        sans: ['"Be Vietnam Pro"', 'system-ui', 'sans-serif']
      }}
    }} }} }}
  </script>
  <script src="https://unpkg.com/lucide@1.93.0/dist/umd/lucide.min.js"></script>
  <link rel="stylesheet" href="../assets/css/style.css" />
  <link rel="stylesheet" href="../assets/css/tour-page.css" />
</head>
<body class="bg-paper text-ink antialiased pb-24 lg:pb-0">

  <header class="sticky top-0 z-40 bg-white/95 backdrop-blur-md border-b border-hairline">
    <div class="max-w-6xl mx-auto px-4 sm:px-6 h-16 flex items-center gap-6">
      <a href="../index.html" class="flex items-center gap-2 shrink-0 text-forest font-extrabold" aria-label="{BRAND} - Trang chủ">
        <svg class="w-7 h-7" viewBox="0 0 32 32" fill="none"><path d="M4 26L12 10L17 18L21 11L28 26H4Z" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/><circle cx="23" cy="8" r="2.5" fill="currentColor"/></svg>
        <span class="hidden sm:inline font-display tracking-tight">ĐI CÙNG GIÓ</span>
      </a>
      <nav aria-label="Mục trong trang" class="flex-1 min-w-0 flex items-center gap-5 sm:gap-6 overflow-x-auto no-scrollbar">{nav_html}</nav>
      <div class="flex items-center gap-2 shrink-0">
        <button type="button" data-wishlist-id="{tour['id']}" aria-label="Lưu tour yêu thích" aria-pressed="false" class="w-9 h-9 rounded-lg border border-hairline bg-white text-ink-secondary hover:text-rose-700 hover:border-rose-300 flex items-center justify-center transition-colors cursor-pointer" title="Lưu tour quan tâm">
          <i data-lucide="heart" class="w-4 h-4"></i>
        </button>
        <button type="button" data-share aria-label="Chia sẻ cung đường này" class="w-9 h-9 rounded-lg border border-hairline bg-white text-ink-secondary hover:text-forest hover:border-forest flex items-center justify-center transition-colors cursor-pointer" title="Sao chép link chia sẻ">
          <i data-lucide="share-2" class="w-4 h-4"></i>
        </button>
        <a href="#booking" class="hidden lg:inline-flex rounded-lg bg-forest px-4 py-2 text-sm font-bold text-white hover:bg-forest-dark transition-colors">Đăng ký</a>
      </div>
    </div>
  </header>

  <main>
    <section id="home" class="dark-surface relative isolate flex min-h-[78svh] max-h-[800px] items-end overflow-hidden bg-pine text-white scroll-mt-16">
      <img src="{e(asset(tour['image']))}" alt="{e(tour['title'])}" fetchpriority="high" class="absolute inset-0 -z-10 h-full w-full object-cover ken-burns"/>
      <div class="absolute inset-0 -z-10 bg-gradient-to-t from-[#0A1B15]/95 via-[#0A1B15]/68 to-[#0A1B15]/30"></div>
      <div class="absolute inset-0 -z-10 bg-gradient-to-r from-[#0A1B15]/75 via-[#0A1B15]/35 to-transparent"></div>
      <div class="w-full max-w-6xl mx-auto px-4 sm:px-6 pb-12 pt-28">
        <nav aria-label="Breadcrumb" class="text-xs sm:text-sm text-white/80 flex flex-wrap items-center gap-1.5">
          <a href="../index.html" class="hover:text-white">Trang chủ</a>
          <span aria-hidden="true">/</span>
          <a href="../index.html#tours-section" class="hover:text-white">Cung đường</a>
          <span aria-hidden="true">/</span>
          <span class="text-amber-300 font-semibold tabular-nums">{e(tour['code'])}</span>
        </nav>

        <h1 class="font-display mt-3 text-3xl sm:text-5xl lg:text-[52px] font-extrabold leading-[1.08] max-w-3xl">{e(tour['title'])}</h1>
        <p class="mt-3 max-w-2xl text-base sm:text-lg text-white/88 leading-relaxed">{e(tour['shortSummary'])}</p>
        <p class="mt-2.5 flex items-center gap-1.5 text-sm text-emerald-200"><i data-lucide="map-pin" class="w-4 h-4"></i>{e(tour['location'])}</p>

        <!-- Clean Hairline Specification Strip (zero frosted glass boxes) -->
        <dl class="mt-7 pt-5 border-t border-white/25 grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-5 gap-x-6 gap-y-4 max-w-5xl">{stats_html}
        </dl>

        <div class="mt-7 flex flex-col sm:flex-row gap-3">
          <a href="#booking" class="rounded-lg bg-amber-400 px-7 py-3.5 text-center font-bold text-pine hover:bg-amber-300 transition-colors">Đăng ký giữ chỗ</a>
          <a href="https://zalo.me/{HOTLINE}" target="_blank" rel="noopener" class="rounded-lg border border-white/35 px-7 py-3.5 text-center font-semibold text-white hover:bg-white/10 transition-colors">Hỏi nhanh qua Zalo</a>
        </div>
      </div>
    </section>

    <div class="max-w-6xl mx-auto px-4 sm:px-6 pt-12 grid lg:grid-cols-[minmax(0,1fr)_360px] gap-12">
      <div class="min-w-0 divide-y divide-hairline">
        <section id="route" class="scroll-mt-24 pb-12">
          <div class="flex items-end justify-between gap-4">
            <div>
              <h2 class="font-display text-2xl sm:text-3xl font-extrabold text-ink">Cung đường</h2>
              <p class="mt-1 text-sm text-ink-secondary tabular-nums">{e(tour['trekDistance'])} · Độ khó {tour['difficultyLevel']}/5 ({e(tour['difficultyText'])})</p>
            </div>
            <div class="shrink-0 whitespace-nowrap">{replay}</div>
          </div>
          {route_body}
        </section>

        <section id="about" class="scroll-mt-24 py-12">
          <h2 class="font-display text-2xl sm:text-3xl font-extrabold text-ink">Giới thiệu</h2>
          <p class="mt-4 text-ink leading-relaxed text-[16px] max-w-[62ch]">{e(tour['description'])}</p>
          <p class="mt-3 text-ink-secondary leading-relaxed max-w-[62ch]">{e(tour['routeMap'])}</p>
          <ul class="mt-6 space-y-2.5 text-ink">{highlights}</ul>
          <aside class="mt-8 pt-6 border-t border-hairline max-w-[62ch]">
            <h3 class="font-display font-bold text-ink text-lg">Câu chuyện địa danh</h3>
            <p class="mt-2 text-ink-secondary leading-relaxed">{e(tour['historyStory'])}</p>
          </aside>
        </section>

        <section id="schedule" class="scroll-mt-24 py-12">
          <h2 class="font-display text-2xl sm:text-3xl font-extrabold text-ink">Lịch trình</h2>
          <p class="mt-1 text-sm text-ink-secondary">{e(tour['duration'])} · Điểm đón: {e(tour['pickupPoint'])}</p>
          <ol class="mt-7">{timeline}
          </ol>
        </section>

        <section id="notice" class="scroll-mt-24 py-12">
          <h2 class="font-display text-2xl sm:text-3xl font-extrabold text-ink">Chi phí và lưu ý</h2>
          <div class="mt-6 border-y border-hairline py-6 grid gap-8 {'md:grid-cols-2 md:divide-x divide-hairline' if excluded else ''}">
            <div>
              <h3 class="font-bold text-ink">Giá tour đã gồm</h3>
              <ul class="mt-3 space-y-2 text-sm text-ink-secondary">{included}</ul>
            </div>
            {f'<div class="md:pl-8"><h3 class="font-bold text-ink">Chưa gồm</h3><ul class="mt-3 space-y-2 text-sm text-ink-secondary">{excluded}</ul></div>' if excluded else ''}
          </div>
          <div class="mt-2">{acc_html}
          </div>
        </section>
      </div>

      <aside id="booking" aria-label="Đăng ký tour" class="scroll-mt-24 pb-12 lg:sticky lg:top-24 lg:self-start">
        <div class="rounded-xl bg-white border border-hairline overflow-hidden">
          <div class="px-6 py-5 border-b border-hairline">
            <p class="text-xs font-semibold text-ink-secondary">Giá trọn gói</p>
            <p class="mt-1 text-3xl font-extrabold text-forest tabular-nums">{price}<span class="text-sm font-medium text-ink-secondary"> / người</span></p>
            <p class="mt-1 text-xs text-ink-secondary">{e(tour['minPax'])} · {e(tour['departureFrequency'])}</p>
          </div>
          <form id="booking-form" class="p-6 space-y-4" novalidate data-tour="{e(tour['title'])}" data-price="{tour['priceNum']}" data-dates='{e(upcoming)}'>
            <h2 class="font-display font-bold text-ink text-base">Để lại số, leader gọi tư vấn lịch đi</h2>
            <div>
              <label for="bk-date" class="text-xs font-semibold text-ink">Ngày muốn đi</label>
              <input id="bk-date" name="date" type="date" required class="mt-1 w-full rounded-lg border border-hairline px-3 py-2.5 text-sm text-ink focus:border-forest focus:outline-none"/>
              <div id="bk-date-chips" class="mt-2 flex flex-wrap gap-1.5"></div>
            </div>
            <div class="grid grid-cols-[120px_1fr] gap-3.5">
              <div>
                <label for="bk-pax" class="text-xs font-semibold text-ink">Số khách</label>
                <div class="mt-1 flex items-center border-b border-hairline focus-within:border-forest">
                  <button type="button" data-pax-step="-1" aria-label="Giảm 1 khách" class="w-8 h-10 flex items-center justify-center text-ink hover:text-forest font-bold cursor-pointer">−</button>
                  <input id="bk-pax" name="pax" type="number" min="1" max="40" value="1" required class="w-full text-center text-sm font-bold text-ink bg-transparent py-2 focus:outline-none tabular-nums"/>
                  <button type="button" data-pax-step="1" aria-label="Tăng 1 khách" class="w-8 h-10 flex items-center justify-center text-ink hover:text-forest font-bold cursor-pointer">+</button>
                </div>
              </div>
              <div>
                <label for="bk-phone" class="text-xs font-semibold text-ink">Số điện thoại (Zalo)</label>
                <input id="bk-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required pattern="(\\+84|0)[0-9 .]{{8,12}}" placeholder="09xx xxx xxx" class="mt-1 w-full rounded-lg border border-hairline px-3 py-2.5 text-sm text-ink placeholder:text-ink-secondary focus:border-forest focus:outline-none"/>
              </div>
            </div>
            <div>
              <label for="bk-name" class="text-xs font-semibold text-ink">Họ tên</label>
              <input id="bk-name" name="name" type="text" autocomplete="name" required placeholder="Nguyễn Văn A" class="mt-1 w-full rounded-lg border border-hairline px-3 py-2.5 text-sm text-ink placeholder:text-ink-secondary focus:border-forest focus:outline-none"/>
            </div>
            <p class="pt-2 border-t border-hairline flex justify-between text-sm"><span class="text-ink-secondary">Tạm tính</span><strong id="bk-total" class="text-forest font-extrabold tabular-nums">{price}</strong></p>
            <p id="bk-error" class="hidden text-xs font-semibold text-rose-700" role="alert"></p>
            <button type="submit" class="w-full rounded-lg bg-forest py-3 font-bold text-sm text-white hover:bg-forest-dark transition-colors cursor-pointer">Gửi yêu cầu tư vấn</button>
            <p class="text-xs text-ink-secondary leading-relaxed">Chưa mất phí khi gửi. Leader gọi lại xác nhận lịch và chi phí trước khi bạn thanh toán.</p>
          </form>
          <div id="booking-done" class="hidden p-6 space-y-3" aria-live="polite"></div>
          <div class="grid grid-cols-2 border-t border-hairline text-sm">
            <a href="https://zalo.me/{HOTLINE}" target="_blank" rel="noopener" class="py-3 text-center font-bold text-forest hover:bg-paper transition-colors">Nhắn Zalo</a>
            <a href="tel:{HOTLINE}" class="py-3 text-center font-bold text-ink border-l border-hairline hover:bg-paper hover:text-forest transition-colors tabular-nums">{HOTLINE_TXT}</a>
          </div>
        </div>
      </aside>
    </div>
{images}
    <section id="related" class="scroll-mt-24 bg-paper border-t border-hairline py-16 sm:py-20">
      <div class="max-w-6xl mx-auto px-4 sm:px-6">
        <h2 class="font-display text-2xl sm:text-3xl font-extrabold text-ink">Các cung đường tương tự</h2>
        <div class="mt-8 flex sm:grid sm:grid-cols-2 lg:grid-cols-3 gap-x-8 gap-y-12 overflow-x-auto sm:overflow-visible snap-x snap-mandatory no-scrollbar pb-2">{related}
        </div>
      </div>
    </section>
  </main>

  <footer class="dark-surface bg-pine-deep text-stone-300">
    <div class="max-w-6xl mx-auto px-4 sm:px-6 py-12 grid sm:grid-cols-3 gap-8 text-sm">
      <div>
        <p class="font-display text-lg font-extrabold text-white">{BRAND}</p>
        <p class="mt-2">Khám phá thiên nhiên, chinh phục mọi giới hạn.</p>
      </div>
      <div>
        <h2 class="font-bold text-white">Liên hệ</h2>
        <ul class="mt-2 space-y-1.5">
          <li><a href="tel:{HOTLINE}" class="hover:text-white tabular-nums">Hotline {HOTLINE_TXT}</a></li>
          <li><a href="https://zalo.me/{HOTLINE}" target="_blank" rel="noopener" class="hover:text-white tabular-nums">Zalo {HOTLINE_TXT}</a></li>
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

  <div class="fixed inset-x-0 bottom-0 z-40 bg-white border-t border-hairline px-4 py-3 lg:hidden">
    <div class="mx-auto flex max-w-xl items-center gap-4">
      <div class="min-w-0">
        <p class="text-xs text-ink-secondary">Giá trọn gói</p>
        <p class="font-extrabold text-forest text-lg leading-tight tabular-nums">{price}</p>
      </div>
      <a href="#booking" class="ml-auto rounded-lg bg-forest px-5 py-2.5 text-sm font-bold text-white">Đăng ký giữ chỗ</a>
    </div>
  </div>

  <button id="tour-back-to-top" type="button" aria-label="Cuộn lên đầu trang" title="Lên đầu trang" class="fixed right-4 bottom-24 lg:bottom-6 z-40 w-10 h-10 rounded-lg bg-white text-ink border border-hairline shadow-md flex items-center justify-center hover:border-forest hover:text-forest cursor-pointer">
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
