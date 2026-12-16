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
# Elevation profile (simulated shape; summit altitude and total km are real)
# --------------------------------------------------------------------------
W, H = 1000, 260
PAD_L, PAD_R, PAD_T, PAD_B = 16, 16, 44, 30


def trek_days(tour):
    """Days that involve walking. Night-bus 'Ngày 0' / 'Đêm 0' is travel only."""
    days = [d for d in tour['itinerary'] if is_day_label(d['day'])]
    if not days:  # day trip: whole itinerary is one trekking day
        return [{'label': 'Trong ngày', 'text': ' '.join(d['title'] for d in tour['itinerary'])}]
    days = [d for d in days if not re.match(r'^(Ngày|Đêm)\s*0\b', d['day'], re.I)]
    return [{'label': d['day'], 'text': d['title'] + ' ' + d['desc']} for d in days]


def profile(tour):
    alt = altitude_m(tour['altitude'])
    total = first_km(tour['trekDistance'])
    if tour['category'] == 'charity' or not alt or not total:
        return None
    days = trek_days(tour)
    known = [first_km(d['label'] + ' ' + d['text'].split('.')[0]) for d in days]
    # Only trust a per-day km if it's plausible (e.g. "Lán 2.400m" must not read as km).
    known = [k if k and k < total else None for k in known]
    rest = total - sum(k for k in known if k)
    unknown = sum(1 for k in known if not k)
    if unknown and rest <= 0:
        known, rest, unknown = [None] * len(days), total, len(days)
    kms = [k if k else (rest / unknown) for k in known]
    summit_i = next((i for i, d in enumerate(days) if re.search(r'đỉnh|chạm|chinh phục', d['text'].split('.')[0], re.I)),
                    len(days) - 1)
    start = sum(kms[:summit_i])
    # Multi-day treks sleep high and summit early next morning; day trips summit mid-day.
    summit_x = start + kms[summit_i] * (0.5 if summit_i == 0 else 0.25)
    return {'alt': alt, 'total': total, 'days': days, 'kms': kms, 'summit_x': summit_x}


def chart_svg(p, title):
    total, sx = p['total'], p['summit_x']
    iw, ih = W - PAD_L - PAD_R, H - PAD_T - PAD_B
    base = 0.14  # start point sits above the axis: base altitude is unknown, not sea level

    def rel(x):
        if x <= sx:
            r = (x / sx) ** 0.85 if sx else 1
        else:
            r = 1 - ((x - sx) / (total - sx)) ** 1.15 if total > sx else 1
        wobble = 0.035 * math.sin(x / total * math.pi * 7) * math.sin(r * math.pi)
        return base + (1 - base) * max(0.0, min(1.0, r + wobble))

    X = lambda x: PAD_L + x / total * iw
    Y = lambda r: PAD_T + (1 - r) * ih
    steps = 80
    pts = [(X(total * i / steps), Y(rel(total * i / steps))) for i in range(steps + 1)]
    pts.append((X(sx), Y(1.0)))
    pts.sort()
    line = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    area = f'{line} L{X(total):.1f},{Y(0):.1f} L{X(0):.1f},{Y(0):.1f} Z'

    dividers, acc = [], 0
    for k in p['kms'][:-1]:
        acc += k
        x = X(acc)
        dividers.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{PAD_T - 14}" y2="{Y(0):.1f}" stroke="#1E4D3B" stroke-opacity=".25" stroke-dasharray="4 5"/>')

    tx, ty = X(sx), Y(1.0)
    anchor = 'end' if tx > W * 0.8 else ('start' if tx < W * 0.2 else 'middle')
    return f'''<svg viewBox="0 0 {W} {H}" class="w-full h-auto" role="img" aria-label="Biểu đồ mô phỏng độ cao cung đường {e(title)}">
  <defs>
    <linearGradient id="elev-fill" x1="0" x2="0" y1="0" y2="1">
      <stop offset="0" stop-color="#1E4D3B" stop-opacity=".35"/>
      <stop offset="1" stop-color="#1E4D3B" stop-opacity=".02"/>
    </linearGradient>
  </defs>
  <line x1="{PAD_L}" x2="{W - PAD_R}" y1="{ty:.1f}" y2="{ty:.1f}" stroke="#1E4D3B" stroke-opacity=".15" stroke-dasharray="2 6"/>
  {''.join(dividers)}
  <path d="{area}" fill="url(#elev-fill)"/>
  <path id="elev-line" d="{line}" fill="none" stroke="#1E4D3B" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round" pathLength="1" stroke-dasharray="1">
    <animate id="elev-draw" attributeName="stroke-dashoffset" from="1" to="0" dur="3.2s" begin="indefinite" fill="freeze" calcMode="spline" keySplines=".4 0 .2 1" keyTimes="0;1"/>
  </path>
  <circle r="7" fill="#fff" stroke="#1E4D3B" stroke-width="3" visibility="hidden">
    <set attributeName="visibility" to="visible" begin="elev-walk.begin"/>
    <animateMotion id="elev-walk" dur="3.2s" begin="indefinite" fill="freeze" calcMode="spline" keySplines=".4 0 .2 1" keyTimes="0;1" keyPoints="0;1" path="{line}" />
  </circle>
  <g transform="translate({tx:.1f},{ty:.1f})">
    <circle r="5" fill="#F59E0B"/>
    <text y="-14" text-anchor="{anchor}" font-size="20" font-weight="800" fill="#1E4D3B">⛰ {vnd(p['alt'])[:-1]} m</text>
  </g>
</svg>'''


def chart_day_labels(p):
    total = p['total']
    cols = ' '.join(f'{k / total:.4f}fr' for k in p['kms'])
    cells = ''.join(
        f'<div class="truncate px-1"><span class="font-bold text-gray-800">{e(d["label"])}</span> · {k:g} km</div>'
        for d, k in zip(p['days'], (round(k, 1) for k in p['kms'])))
    return f'<div class="grid text-center text-[11px] sm:text-xs text-gray-500 mt-1" style="grid-template-columns:{cols}">{cells}</div>'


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
    return f'''
        <a href="{e(t['slug'])}.html" class="group snap-start shrink-0 w-[78%] sm:w-auto bg-white rounded-2xl overflow-hidden border border-gray-100 shadow-sm hover:shadow-md transition-all flex flex-col">
          <div class="relative aspect-[4/3] overflow-hidden bg-gray-100">
            <img src="{e(asset(t['image']))}" alt="{e(t['title'])}" loading="lazy" class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"/>
            <span class="absolute top-2.5 left-2.5 bg-forest/90 text-white text-[11px] font-bold px-2 py-0.5 rounded-full">{e(t['badge'])}</span>
            <span class="absolute bottom-2.5 left-2.5 bg-black/65 text-white text-[11px] font-semibold px-2 py-0.5 rounded-md">⛰ {e(t['altitude'])}</span>
          </div>
          <div class="p-4 flex flex-col flex-1">
            <h3 class="font-bold text-gray-900 leading-snug line-clamp-2 group-hover:text-forest">{e(t['title'])}</h3>
            <div class="mt-2 flex items-center gap-3 text-xs text-gray-500">
              <span>{e(t['duration'])}</span>{difficulty_bars(t['difficultyLevel'])}
            </div>
            <p class="mt-2 text-sm text-gray-600 line-clamp-2">{e(t['shortSummary'])}</p>
            <div class="mt-auto pt-3 flex items-center justify-between">
              <span class="font-extrabold text-forest">{vnd(t['priceNum'])}</span>
              <span class="text-sm font-semibold text-forest group-hover:underline">Xem tour →</span>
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
    p = profile(tour)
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
              <div class="mt-1 text-lg font-extrabold flex items-center">{val}</div>
            </div>''' for ic, lb, val in stats)

    if p:
        route_body = f'''
            {chart_svg(p, tour['title'])}
            {chart_day_labels(p)}
            <p class="mt-3 text-xs text-gray-500">Hình dáng đường đi là mô phỏng theo lịch trình. Độ cao đỉnh và tổng quãng đường lấy theo thông tin tour.</p>'''
        replay = '''<button type="button" data-replay class="inline-flex items-center gap-1.5 rounded-full border border-gray-200 px-3 py-1.5 text-xs font-semibold text-gray-700 hover:border-forest hover:text-forest"><i data-lucide="rotate-ccw" class="w-3.5 h-3.5"></i> Chạy lại</button>'''
    else:
        route_body, replay = '', ''
    steps = ''.join(
        f'<li class="flex items-start gap-3"><span class="mt-0.5 w-6 h-6 shrink-0 rounded-full {"bg-amber-400 text-gray-900" if re.match(r"(Đỉnh|Chóp)\b", s) else "bg-forest text-white"} text-xs font-bold flex items-center justify-center">{i + 1}</span><span class="text-gray-700">{e(s)}</span></li>'
        for i, s in enumerate(tour['routeSteps']))

    timeline = ''.join(f'''
            <li class="relative pl-10 pb-8 last:pb-0">
              <span class="absolute left-0 top-0 w-7 h-7 rounded-full bg-forest text-white flex items-center justify-center"><i data-lucide="{'flag' if i == len(tour['itinerary']) - 1 else 'map-pin'}" class="w-3.5 h-3.5"></i></span>
              <span class="absolute left-[13px] top-8 bottom-1 w-px bg-forest/20"></span>
              <p class="text-xs font-bold uppercase tracking-wider text-amber-600">{e(d['day'])}</p>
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
        <h2 class="text-2xl sm:text-3xl font-extrabold text-gray-900">Ảnh thực tế cung đường</h2>
        <p class="mt-1 text-gray-500">Bấm vào ảnh để xem cỡ lớn.</p>
        <div class="mt-6 grid grid-cols-2 sm:grid-cols-4 gap-3">{thumbs}</div>
      </div>
    </section>
    <dialog id="lightbox" class="backdrop:bg-black/85 bg-transparent p-0 max-w-[min(96vw,1200px)]">
      <form method="dialog"><button class="absolute top-2 right-2 w-10 h-10 rounded-full bg-black/60 text-white text-2xl leading-none" aria-label="Đóng">×</button></form>
      <img alt="" class="max-h-[85vh] w-auto rounded-xl"/>
      <p class="mt-2 text-center text-sm text-white/90"></p>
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
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {{ theme: {{ extend: {{
      colors: {{ forest: {{ DEFAULT: '#1E4D3B', dark: '#15382B', light: '#2A6A52' }}, mint: {{ soft: '#E6F4EA' }}, cream: '#F6F7F2' }},
      fontFamily: {{ sans: ['"Plus Jakarta Sans"', 'Montserrat', 'sans-serif'] }}
    }} }} }}
  </script>
  <script src="https://unpkg.com/lucide@1.93.0/dist/umd/lucide.min.js"></script>
  <link rel="stylesheet" href="../assets/css/style.css" />
  <link rel="stylesheet" href="../assets/css/tour-page.css" />
</head>
<body class="bg-cream text-gray-800 antialiased pb-24 lg:pb-0">

  <header class="sticky top-0 z-40 bg-white/90 backdrop-blur-md shadow-[0_2px_20px_rgba(0,0,0,0.05)]">
    <div class="max-w-6xl mx-auto px-4 sm:px-6 h-16 flex items-center gap-4">
      <a href="../index.html" class="flex items-center gap-2 shrink-0 text-forest font-extrabold" aria-label="{BRAND} - Trang chủ">
        <svg class="w-8 h-8" viewBox="0 0 32 32" fill="none"><path d="M4 26L12 10L17 18L21 11L28 26H4Z" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"/><circle cx="23" cy="8" r="2.5" fill="currentColor"/></svg>
        <span class="hidden sm:inline">ĐI CÙNG GIÓ</span>
      </a>
      <nav aria-label="Mục trong trang" class="flex-1 min-w-0 flex items-center gap-1 overflow-x-auto no-scrollbar">{nav_html}</nav>
      <div class="hidden lg:flex items-center gap-3 shrink-0">
        <a href="#booking" class="rounded-full bg-forest px-5 py-2.5 text-sm font-bold text-white hover:bg-forest-dark">Đăng ký</a>
      </div>
    </div>
  </header>

  <main>
    <section id="home" class="relative isolate flex min-h-[86svh] items-end overflow-hidden bg-gray-900 text-white scroll-mt-16">
      <img src="{e(asset(tour['image']))}" alt="{e(tour['title'])}" fetchpriority="high" class="absolute inset-0 -z-10 h-full w-full object-cover ken-burns"/>
      <div class="absolute inset-0 -z-10 bg-gradient-to-t from-black/85 via-black/35 to-black/10"></div>
      <div class="w-full max-w-6xl mx-auto px-4 sm:px-6 pb-12 pt-28">
        <nav aria-label="Breadcrumb" class="text-sm text-white/75">
          <a href="../index.html" class="hover:text-white">Trang chủ</a> <span class="mx-1">/</span>
          <a href="../index.html#tours-section" class="hover:text-white">Tour</a> <span class="mx-1">/</span>
          <span class="text-white">{e(tour['code'])}</span>
        </nav>
        <span class="mt-4 inline-block rounded-full bg-amber-400 px-3 py-1 text-xs font-bold text-gray-900">{e(tour['badge'])}</span>
        <h1 class="mt-3 text-3xl sm:text-5xl font-black leading-tight max-w-3xl">{e(tour['title'])}</h1>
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
              <h2 class="text-2xl sm:text-3xl font-extrabold text-gray-900">Cung đường</h2>
              <p class="mt-1 text-gray-500">{e(tour['trekDistance'])} • Độ khó {tour['difficultyLevel']}/5 ({e(tour['difficultyText'])})</p>
            </div>
            <div class="shrink-0 whitespace-nowrap">{replay}</div>
          </div>
          <div class="mt-5 rounded-3xl bg-white p-4 sm:p-6 shadow-sm ring-1 ring-gray-100" data-chart>
            {route_body}
            <ol class="{'mt-6 pt-5 border-t border-gray-100 ' if p else ''}grid sm:grid-cols-2 gap-3 text-sm">{steps}</ol>
          </div>
        </section>

        <section id="about" class="scroll-mt-28 pb-12">
          <h2 class="text-2xl sm:text-3xl font-extrabold text-gray-900">Giới thiệu</h2>
          <p class="mt-4 text-gray-700 leading-relaxed text-[17px]">{e(tour['description'])}</p>
          <p class="mt-3 text-gray-600 leading-relaxed">{e(tour['routeMap'])}</p>
          <ul class="mt-5 space-y-2.5 text-gray-700">{highlights}</ul>
          <aside class="mt-7 rounded-3xl border-l-4 border-forest bg-white p-5 sm:p-6 shadow-sm">
            <h3 class="flex items-center gap-2 font-bold text-gray-900"><i data-lucide="book-open" class="w-4 h-4 text-forest"></i>Câu chuyện địa danh</h3>
            <p class="mt-2 text-gray-600 leading-relaxed">{e(tour['historyStory'])}</p>
          </aside>
        </section>

        <section id="schedule" class="scroll-mt-28 pb-12">
          <h2 class="text-2xl sm:text-3xl font-extrabold text-gray-900">Lịch trình</h2>
          <p class="mt-1 text-gray-500">{e(tour['duration'])} • Điểm đón: {e(tour['pickupPoint'])}</p>
          <ol class="mt-6">{timeline}
          </ol>
        </section>

        <section id="notice" class="scroll-mt-28 pb-12">
          <h2 class="text-2xl sm:text-3xl font-extrabold text-gray-900">Chi phí và lưu ý</h2>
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
        <div class="rounded-3xl bg-white shadow-lg ring-1 ring-gray-100 overflow-hidden">
          <div class="bg-forest text-white p-5">
            <p class="text-sm text-white/75">Giá tour</p>
            <p class="text-3xl font-black">{price}<span class="text-base font-semibold text-white/75">/người</span></p>
            <p class="mt-1 text-sm text-emerald-100">{e(tour['minPax'])} • {e(tour['departureFrequency'])}</p>
          </div>
          <form id="booking-form" class="p-5 space-y-4" novalidate data-tour="{e(tour['title'])}" data-price="{tour['priceNum']}" data-dates='{e(upcoming)}'>
            <h2 class="font-extrabold text-gray-900 text-lg">Để lại số, leader gọi tư vấn lịch đi</h2>
            <div>
              <label for="bk-date" class="text-sm font-semibold text-gray-700">Ngày muốn đi</label>
              <input id="bk-date" name="date" type="date" required class="mt-1 w-full rounded-xl border-gray-200 border px-3 py-2.5 focus:border-forest focus:ring-forest"/>
              <div id="bk-date-chips" class="mt-2 flex flex-wrap gap-1.5"></div>
            </div>
            <div class="grid grid-cols-[110px_1fr] gap-3">
              <div>
                <label for="bk-pax" class="text-sm font-semibold text-gray-700">Số khách</label>
                <input id="bk-pax" name="pax" type="number" min="1" max="40" value="1" required class="mt-1 w-full rounded-xl border-gray-200 border px-3 py-2.5"/>
              </div>
              <div>
                <label for="bk-phone" class="text-sm font-semibold text-gray-700">Số điện thoại (Zalo)</label>
                <input id="bk-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required pattern="(\\+84|0)[0-9 .]{{8,12}}" placeholder="09xx xxx xxx" class="mt-1 w-full rounded-xl border-gray-200 border px-3 py-2.5"/>
              </div>
            </div>
            <div>
              <label for="bk-name" class="text-sm font-semibold text-gray-700">Họ tên</label>
              <input id="bk-name" name="name" type="text" autocomplete="name" required class="mt-1 w-full rounded-xl border-gray-200 border px-3 py-2.5"/>
            </div>
            <p class="flex justify-between text-sm"><span class="text-gray-500">Tạm tính</span><strong id="bk-total" class="text-forest">{price}</strong></p>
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
    <section id="related" class="scroll-mt-28 bg-gradient-to-b from-mint-soft to-cream py-14 sm:py-20">
      <div class="max-w-6xl mx-auto px-4 sm:px-6">
        <h2 class="text-2xl sm:text-3xl font-extrabold text-gray-900">Tour tương tự</h2>
        <div class="mt-6 flex sm:grid sm:grid-cols-2 lg:grid-cols-3 gap-4 overflow-x-auto sm:overflow-visible snap-x snap-mandatory no-scrollbar pb-2">{related}
        </div>
      </div>
    </section>
  </main>

  <footer class="bg-stone-900 text-stone-300">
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

  <div class="fixed inset-x-0 bottom-0 z-40 rounded-t-3xl bg-white/95 px-4 py-3 shadow-[0_-10px_30px_-12px_rgba(0,0,0,0.25)] backdrop-blur-md lg:hidden">
    <div class="mx-auto flex max-w-xl items-center gap-4">
      <div class="min-w-0">
        <p class="text-xs text-gray-500">Giá tour</p>
        <p class="font-extrabold text-forest text-lg leading-tight">{price}</p>
      </div>
      <a href="#booking" class="ml-auto rounded-full bg-forest px-6 py-3 font-bold text-white">Đăng ký giữ chỗ</a>
    </div>
  </div>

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
