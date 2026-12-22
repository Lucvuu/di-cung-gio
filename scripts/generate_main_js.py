import json, sys
sys.stdout.reconfigure(encoding='utf-8')

# Load the 20 verified tours from scripts/parsed_tours.json
with open('scripts/parsed_tours.json', 'r', encoding='utf-8') as f:
    tours_data = json.load(f)

# trail only feeds the tour detail pages (build_tour_pages.py), not the homepage
tours_json_str = json.dumps(
    [{k: v for k, v in t.items() if k != "trail"} for t in tours_data],
    ensure_ascii=False,
    indent=2,
)

js_content = f"""/**
 * TREKKING ĐI CÙNG GIÓ — Editorial Outdoor Interactive Controller
 * Generated from scripts/parsed_tours.json via scripts/generate_main_js.py
 */

const TOURS_DATA = {tours_json_str};

const FEATURED_LEDGER_IDS = [2, 1, 3, 5, 4, 9, 6];
const HOTLINE = '0965983302';
const HOTLINE_DISPLAY = '0965 983 302';
const INITIAL_VISIBLE_COUNT = 6;

// ==========================================
// APP STATE
// ==========================================
let currentCategory = 'all';
let currentDifficulty = 'all';
let currentDuration = 'all';
let currentSort = 'popular';
let currentScheduleTab = 'all';
let searchKeyword = '';
let showAllTours = false;

let heroCurrentIndex = 0;
let heroSlideTimer = null;

const prefersReducedMotion = () =>
  window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

let wishlist = new Set();
try {{
  const saved = localStorage.getItem('dicunggio_wishlist');
  if (saved) wishlist = new Set(JSON.parse(saved));
}} catch (_) {{}}

// ==========================================
// INITIALIZATION
// ==========================================
function initApp() {{
  setupHeaderScroll();
  initHeroSlider();
  setupCategoryTabs();
  renderTours();
  renderSchedule();
  setupBackToTop();
  setupScrollSpy();
  setupMobileNav();
  setupQuickBookingForm();
  setupGlobalKeyboard();
  updateWishlistBadges();
  initLucideIcons();
}}

if (document.readyState === 'loading') {{
  document.addEventListener('DOMContentLoaded', initApp);
}} else {{
  initApp();
}}

function initLucideIcons() {{
  if (typeof lucide !== 'undefined' && lucide.createIcons) {{
    lucide.createIcons();
  }}
}}

function formatCurrency(amount) {{
  return new Intl.NumberFormat('vi-VN').format(amount) + 'đ';
}}

function vnDateToIso(vnDate) {{
  if (!vnDate) return '';
  const parts = vnDate.split('/');
  return parts.length === 3 ? `${{parts[2]}}-${{parts[1]}}-${{parts[0]}}` : '';
}}

function todayIso() {{
  const d = new Date();
  return `${{d.getFullYear()}}-${{String(d.getMonth() + 1).padStart(2, '0')}}-${{String(d.getDate()).padStart(2, '0')}}`;
}}

function vnWeekday(vnDate) {{
  const d = parseVnDate(vnDate);
  const labels = ['CN', 'T2', 'T3', 'T4', 'T5', 'T6', 'T7'];
  return labels[d.getDay()] || '';
}}

function foldText(s) {{
  return String(s || '').normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').replace(/đ/gi, 'd').toLowerCase();
}}

function escapeHtml(s) {{
  return String(s).replace(/[&<>"']/g, c => ({{ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }})[c]);
}}

function difficultyBarsHtml(level, dark = false) {{
  const lv = Number(level) || 2;
  const on = dark ? 'bg-amber-400' : 'bg-forest';
  const off = dark ? 'bg-white/20' : 'bg-hairline';
  let bars = '';
  for (let i = 0; i < 5; i++) {{
    bars += `<span class="inline-block h-2.5 w-[5px] rounded-full ${{i < lv ? on : off}}"></span>`;
  }}
  return `<span class="inline-flex items-end gap-[2.5px]" role="img" aria-label="Độ khó ${{lv}} trên 5">${{bars}}</span>`;
}}

// ==========================================
// HEADER SCROLL STATE
// ==========================================
function setupHeaderScroll() {{
  const header = document.getElementById('site-header');
  if (!header) return;
  let ticking = false;
  const sync = () => {{
    header.classList.toggle('scrolled', window.scrollY > 40);
    ticking = false;
  }};
  window.addEventListener('scroll', () => {{
    if (!ticking) {{
      requestAnimationFrame(sync);
      ticking = true;
    }}
  }}, {{ passive: true }});
  sync();
}}

// ==========================================
// HERO MULTI-SLIDE + INLINE EXPEDITION FINDER
// ==========================================
function initHeroSlider() {{
  const hero = document.getElementById('home');
  const slides = document.querySelectorAll('.hero-slide');
  const segs = document.querySelectorAll('.hero-seg');
  const titleEl = document.getElementById('hero-slide-title');
  const altEl = document.getElementById('hero-slide-alt');
  const linkEl = document.getElementById('hero-slide-link');
  const indexEl = document.getElementById('hero-slide-index');
  if (!slides.length) return;

  function showSlide(index) {{
    slides.forEach((slide, i) => {{
      const active = i === index;
      slide.classList.toggle('active', active);
      slide.setAttribute('aria-hidden', String(!active));
      if (active) {{
        if (titleEl && slide.dataset.slideTitle) titleEl.textContent = slide.dataset.slideTitle;
        if (altEl && slide.dataset.slideAlt) altEl.textContent = slide.dataset.slideAlt;
        if (linkEl && slide.dataset.slideHref) linkEl.href = slide.dataset.slideHref;
      }}
    }});

    segs.forEach((seg, i) => {{
      const active = i === index;
      seg.classList.toggle('active', active);
      if (active) seg.setAttribute('aria-current', 'true');
      else seg.removeAttribute('aria-current');
    }});

    if (indexEl) {{
      indexEl.textContent = `${{String(index + 1).padStart(2, '0')}} / ${{String(slides.length).padStart(2, '0')}}`;
    }}
    heroCurrentIndex = index;
  }}

  window.goToHeroSlide = function(index) {{
    showSlide(index);
    resetTimer();
  }};

  function stopTimer() {{
    if (heroSlideTimer) {{
      clearInterval(heroSlideTimer);
      heroSlideTimer = null;
    }}
  }}

  function resetTimer() {{
    stopTimer();
    if (prefersReducedMotion()) return;
    heroSlideTimer = setInterval(() => {{
      showSlide((heroCurrentIndex + 1) % slides.length);
    }}, 6500);
  }}

  if (hero) {{
    hero.addEventListener('mouseenter', stopTimer);
    hero.addEventListener('mouseleave', resetTimer);
  }}

  showSlide(0);
  resetTimer();
}}

window.submitHeroFinder = function(event) {{
  event.preventDefault();
  const q = (document.getElementById('hero-search-input')?.value || '').trim();
  const diff = document.getElementById('hero-diff-select')?.value || 'all';
  const dur = document.getElementById('hero-dur-select')?.value || 'all';

  searchKeyword = q;
  currentDifficulty = diff;
  currentDuration = dur;
  currentCategory = 'all';

  const mainSearch = document.getElementById('tour-search-input');
  if (mainSearch) mainSearch.value = q;
  document.getElementById('tour-search-clear')?.classList.toggle('hidden', !q);

  syncCategoryTabsUI('all');
  syncFilterPillsUI();
  renderTours();

  document.getElementById('tours-section')?.scrollIntoView({{
    behavior: prefersReducedMotion() ? 'auto' : 'smooth',
    block: 'start'
  }});
}};

// ==========================================
// CATEGORY TABS & FILTER PILLS
// ==========================================
function setupCategoryTabs() {{
  document.querySelectorAll('.cat-tab').forEach(tab => {{
    tab.addEventListener('click', () => {{
      const cat = tab.getAttribute('data-category') || 'all';
      filterByCategory(cat, cat === 'all' ? false : true);
    }});
  }});
}}

function syncCategoryTabsUI(cat) {{
  document.querySelectorAll('.cat-tab').forEach(tab => {{
    const active = tab.getAttribute('data-category') === cat;
    tab.classList.toggle('active', active);
    tab.setAttribute('aria-selected', String(active));
  }});
}}

function syncFilterPillsUI() {{
  document.querySelectorAll('[data-diff]').forEach(btn => {{
    btn.classList.toggle('active', btn.dataset.diff === currentDifficulty);
  }});
  document.querySelectorAll('[data-dur]').forEach(btn => {{
    btn.classList.toggle('active', btn.dataset.dur === currentDuration);
  }});
}}

function filterByCategory(cat, expandAll = false) {{
  currentCategory = cat;
  if (cat === 'all') {{
    showAllTours = Boolean(expandAll);
  }}
  syncCategoryTabsUI(cat);

  const titleEl = document.getElementById('section-tour-title');
  if (titleEl) {{
    const titles = {{
      all: showAllTours ? 'Tất cả 20 cung đường' : 'Các cung đường nổi bật',
      trekking: 'Trekking chinh phục đỉnh cao',
      spiritual: 'Hành hương & Non thiêng',
      experience: 'Trải nghiệm rừng & thiên nhiên',
      near_hanoi: 'Đi trong ngày gần Hà Nội',
      charity: 'Hành trình thiện nguyện vùng cao'
    }};
    titleEl.textContent = titles[cat] || 'Các cung đường';
  }}

  renderTours();
}}
window.filterByCategory = filterByCategory;

window.setDifficultyFilter = function(diff) {{
  currentDifficulty = diff;
  syncFilterPillsUI();
  renderTours();
}};

window.toggleDurationFilter = function(dur) {{
  currentDuration = currentDuration === dur ? 'all' : dur;
  syncFilterPillsUI();
  renderTours();
}};

window.handleTourFilterChange = function() {{
  const searchInput = document.getElementById('tour-search-input');
  const clearBtn = document.getElementById('tour-search-clear');
  const sortSelect = document.getElementById('filter-sort');

  searchKeyword = searchInput ? searchInput.value.trim() : '';
  currentSort = sortSelect ? sortSelect.value : 'popular';
  if (clearBtn) clearBtn.classList.toggle('hidden', !searchKeyword);
  renderTours();
}};

window.clearTourSearch = function() {{
  const input = document.getElementById('tour-search-input');
  if (input) {{
    input.value = '';
    input.focus();
  }}
  handleTourFilterChange();
}};

window.resetTourFilters = function() {{
  const input = document.getElementById('tour-search-input');
  const heroInput = document.getElementById('hero-search-input');
  const heroDiff = document.getElementById('hero-diff-select');
  const heroDur = document.getElementById('hero-dur-select');
  const sortSelect = document.getElementById('filter-sort');

  if (input) input.value = '';
  if (heroInput) heroInput.value = '';
  if (heroDiff) heroDiff.value = 'all';
  if (heroDur) heroDur.value = 'all';
  if (sortSelect) sortSelect.value = 'popular';
  document.getElementById('tour-search-clear')?.classList.add('hidden');

  searchKeyword = '';
  currentDifficulty = 'all';
  currentDuration = 'all';
  currentSort = 'popular';
  showAllTours = false;

  syncFilterPillsUI();
  filterByCategory('all', false);
}};

window.toggleShowAllTours = function() {{
  if (currentCategory !== 'all') {{
    resetTourFilters();
    showAllTours = true;
    const titleEl = document.getElementById('section-tour-title');
    if (titleEl) titleEl.textContent = 'Tất cả 20 cung đường';
    renderTours();
    return;
  }}
  showAllTours = !showAllTours;
  const titleEl = document.getElementById('section-tour-title');
  if (titleEl) titleEl.textContent = showAllTours ? 'Tất cả 20 cung đường' : 'Các cung đường nổi bật';
  renderTours();
  if (!showAllTours) {{
    document.getElementById('tours-section')?.scrollIntoView({{
      behavior: prefersReducedMotion() ? 'auto' : 'smooth',
      block: 'start'
    }});
  }}
}};

// ==========================================
// RENDER EDITORIAL EXPEDITION GRID
// ==========================================
function renderTours() {{
  const container = document.getElementById('tour-grid-container');
  if (!container) return;

  let filtered = [...TOURS_DATA];

  if (currentCategory !== 'all') {{
    filtered = filtered.filter(t => t.category === currentCategory || t.subCategory === currentCategory);
  }}
  if (currentDifficulty === 'easy') {{
    filtered = filtered.filter(t => (t.difficultyLevel || 2) <= 2);
  }} else if (currentDifficulty === 'medium') {{
    filtered = filtered.filter(t => t.difficultyLevel === 3);
  }} else if (currentDifficulty === 'hard') {{
    filtered = filtered.filter(t => (t.difficultyLevel || 3) >= 4);
  }}
  if (currentDuration === 'day') {{
    filtered = filtered.filter(t => (t.duration || '').toLowerCase().includes('trong ngày'));
  }} else if (currentDuration === '2d1n') {{
    filtered = filtered.filter(t => (t.duration || '').toLowerCase().includes('2 ngày'));
  }} else if (currentDuration === '3d2n') {{
    filtered = filtered.filter(t => (t.duration || '').toLowerCase().includes('3 ngày'));
  }}
  if (searchKeyword) {{
    const fq = foldText(searchKeyword);
    filtered = filtered.filter(t =>
      foldText([t.title, t.location, t.shortSummary, t.code, t.altitude].join(' ')).includes(fq)
    );
  }}

  if (currentSort === 'price-asc') {{
    filtered.sort((a, b) => (a.priceNum || 0) - (b.priceNum || 0));
  }} else if (currentSort === 'price-desc') {{
    filtered.sort((a, b) => (b.priceNum || 0) - (a.priceNum || 0));
  }} else if (currentSort === 'altitude-desc') {{
    const parseAlt = s => parseInt((s || '').replace(/\\D/g, '') || '0', 10);
    filtered.sort((a, b) => parseAlt(b.altitude) - parseAlt(a.altitude));
  }} else {{
    filtered.sort((a, b) => {{
      if (a.isFeatured && !b.isFeatured) return -1;
      if (!a.isFeatured && b.isFeatured) return 1;
      return (b.reviews || 0) - (a.reviews || 0);
    }});
  }}

  const hasFilters =
    currentCategory !== 'all' ||
    currentDifficulty !== 'all' ||
    currentDuration !== 'all' ||
    currentSort !== 'popular' ||
    searchKeyword !== '';

  const resetBtn = document.getElementById('filter-reset-btn');
  if (resetBtn) {{
    const showReset = hasFilters || showAllTours;
    resetBtn.classList.toggle('hidden', !showReset);
    resetBtn.classList.toggle('inline-flex', showReset);
  }}

  let displayTours = filtered;
  if (!hasFilters && !showAllTours) {{
    displayTours = filtered.slice(0, INITIAL_VISIBLE_COUNT);
  }}

  const countEl = document.getElementById('filter-result-count');
  if (countEl) {{
    countEl.textContent = (!hasFilters && !showAllTours)
      ? `${{displayTours.length}} / ${{filtered.length}} hành trình`
      : `${{filtered.length}} hành trình phù hợp`;
  }}

  const toggleWrap = document.getElementById('tours-toggle-wrapper');
  const toggleBtn = document.getElementById('tours-toggle-btn');
  const topToggle = document.getElementById('top-toggle-all-btn');
  if (toggleWrap && toggleBtn) {{
    if (!hasFilters && filtered.length > INITIAL_VISIBLE_COUNT) {{
      toggleWrap.classList.remove('hidden');
      toggleBtn.innerHTML = showAllTours
        ? '<span>Thu gọn về 6 cung đường nổi bật</span><i data-lucide="chevron-up" class="w-4 h-4"></i>'
        : `<span>Xem tất cả ${{filtered.length}} cung đường</span><i data-lucide="chevron-down" class="w-4 h-4"></i>`;
    }} else {{
      toggleWrap.classList.add('hidden');
    }}
  }}
  if (topToggle) {{
    topToggle.innerHTML = showAllTours
      ? '<span>Thu gọn danh sách</span><i data-lucide="chevron-up" class="w-4 h-4"></i>'
      : '<span>Xem tất cả 20 cung đường</span><i data-lucide="arrow-right" class="w-4 h-4"></i>';
  }}

  if (displayTours.length === 0) {{
    container.innerHTML = `
      <div class="col-span-full py-16 px-6 text-center bg-white rounded-3xl border border-hairline space-y-4">
        <div class="w-14 h-14 mx-auto rounded-full bg-mint-soft text-forest flex items-center justify-center">
          <i data-lucide="compass" class="w-7 h-7"></i>
        </div>
        <h3 class="font-display text-lg font-extrabold text-ink">Chưa tìm thấy cung đường khớp bộ lọc</h3>
        <p class="text-sm text-ink-secondary max-w-md mx-auto">
          Thử bỏ bớt điều kiện hoặc tìm theo địa danh như Tà Xùa, Yên Tử, Kỳ Quan San, Fansipan, Ba Vì.
        </p>
        <button type="button" onclick="resetTourFilters()" class="inline-flex items-center gap-2 px-5 py-2.5 rounded-full bg-forest text-white text-sm font-bold hover:bg-forest-dark transition-colors cursor-pointer">
          <i data-lucide="rotate-ccw" class="w-4 h-4"></i>
          <span>Đặt lại toàn bộ lọc</span>
        </button>
      </div>
    `;
    initLucideIcons();
    return;
  }}

  container.innerHTML = displayTours.map(tour => {{
    const isLiked = wishlist.has(tour.id);
    const displayPrice = tour.priceNum ? formatCurrency(tour.priceNum) : tour.price.replace('/người', '');
    const shortDist = (tour.trekDistance || '12 km').replace(/Khoảng\\s*/gi, '').split('(')[0].trim();
    const nextDate = typeof upcomingDepartures === 'function' ? upcomingDepartures(tour, 1)[0] : '';
    const detailHref = `tours/${{tour.slug}}.html`;
    const metaParts = [tour.location, shortDist, `Độ khó ${{tour.difficultyLevel || 2}}/5`].filter(Boolean);

    return `
      <article class="expedition-card bg-white rounded-2xl border border-hairline overflow-hidden flex flex-col h-full group">
        <!-- Clean Photo Frame (max 2 corners used, zero clutter) -->
        <div class="relative aspect-[4/3] overflow-hidden bg-pine shrink-0">
          <a href="${{detailHref}}" class="block w-full h-full" aria-label="Xem chi tiết ${{escapeHtml(tour.title)}}">
            <img
              src="${{tour.image}}"
              alt="${{escapeHtml(tour.title)}}"
              loading="lazy"
              onerror="this.onerror=null; this.src='assets/images/tour-yen-tu.jpg';"
              class="expedition-card-img w-full h-full object-cover"
            />
            <div class="absolute inset-0 bg-gradient-to-t from-black/35 via-transparent to-black/20 pointer-events-none"></div>
          </a>

          <!-- Single quiet elevation / code tag (Top Left) -->
          <span class="pointer-events-none absolute top-3 left-3 z-10 inline-flex items-center gap-1.5 rounded-full bg-pine/85 backdrop-blur-md text-white font-mono-tech text-xs font-semibold px-3 py-1">
            <span class="text-amber-300">${{escapeHtml(tour.code)}}</span>
            <span class="text-white/40">·</span>
            <span>${{escapeHtml(tour.altitude)}}</span>
          </span>

          <!-- Tactile Heart Button (Top Right, 40px touch target) -->
          <button
            type="button"
            onclick="toggleWishlist(${{tour.id}}, event)"
            title="${{isLiked ? 'Bỏ lưu' : 'Lưu cung đường'}}"
            aria-label="${{isLiked ? 'Bỏ lưu' : 'Lưu'}} ${{escapeHtml(tour.title)}}"
            aria-pressed="${{isLiked}}"
            class="heart-btn absolute top-3 right-3 z-20 w-10 h-10 rounded-full bg-white/90 backdrop-blur-md flex items-center justify-center text-ink hover:bg-white shadow-sm cursor-pointer ${{isLiked ? 'active' : ''}}"
          >
            <i data-lucide="heart" class="w-4 h-4 ${{isLiked ? 'fill-rose-600 text-rose-600' : ''}}"></i>
          </button>
        </div>

        <!-- Editorial Card Body -->
        <div class="p-5 sm:p-6 flex flex-col flex-1">
          <!-- Technical Meta Line -->
          <div class="font-mono-tech text-xs font-medium text-ink-secondary truncate" title="${{escapeHtml(metaParts.join(' · '))}}">
            ${{escapeHtml(metaParts.join(' · '))}}
          </div>

          <!-- Title -->
          <h3 class="font-display text-lg sm:text-xl font-extrabold text-ink leading-snug mt-2 group-hover:text-forest transition-colors line-clamp-2">
            <a href="${{detailHref}}" class="hover:underline underline-offset-4">${{escapeHtml(tour.title)}}</a>
          </h3>

          <!-- Concise 2-line Summary -->
          <p class="text-sm text-ink-secondary leading-relaxed mt-2 line-clamp-2">
            ${{escapeHtml(tour.shortSummary || tour.description)}}
          </p>

          <!-- Hairline Footer: Price + Next Date + Action -->
          <div class="mt-auto pt-5">
            <div class="border-t border-hairline pt-4 flex items-end justify-between gap-3">
              <div class="min-w-0">
                <div class="flex items-baseline gap-1.5">
                  <span class="font-mono-tech text-lg font-extrabold text-forest leading-none">${{displayPrice}}</span>
                  <span class="text-xs text-ink-secondary font-medium">/ ${{escapeHtml(tour.duration)}}</span>
                </div>
                <div class="text-xs text-ink-secondary mt-1.5 truncate tabular-nums">
                  ${{nextDate ? `Khởi hành gần nhất: <strong class="text-ink font-semibold">${{nextDate}}</strong>` : escapeHtml(tour.departureFrequency)}}
                </div>
              </div>

              <a
                href="${{detailHref}}"
                class="inline-flex items-center gap-1 text-sm font-bold text-forest hover:text-forest-dark shrink-0 py-1 group-hover:translate-x-0.5 transition-transform"
              >
                <span>Chi tiết</span>
                <i data-lucide="arrow-right" class="w-4 h-4"></i>
              </a>
            </div>
          </div>
        </div>
      </article>
    `;
  }}).join('');

  initLucideIcons();
}}

// ==========================================
// TRAILHEAD DEPARTURE LEDGER (MIDNIGHT PINE)
// ==========================================
window.setScheduleFilter = function(tab) {{
  currentScheduleTab = tab;
  document.querySelectorAll('.sched-tab').forEach(btn => {{
    const active = btn.dataset.sched === tab;
    btn.classList.toggle('bg-white', active);
    btn.classList.toggle('text-pine', active);
    btn.classList.toggle('bg-white/10', !active);
    btn.classList.toggle('text-white', !active);
  }});
  renderSchedule();
}};

function renderSchedule() {{
  const container = document.getElementById('schedule-list-container');
  if (!container) return;

  let pool = TOURS_DATA;
  if (currentScheduleTab === 'all') {{
    pool = FEATURED_LEDGER_IDS.map(id => TOURS_DATA.find(t => t.id === id)).filter(Boolean);
  }} else if (currentScheduleTab === 'weekend') {{
    pool = TOURS_DATA.filter(t => /2 ngày|3 ngày/i.test(t.duration || ''));
  }} else if (currentScheduleTab === 'day') {{
    pool = TOURS_DATA.filter(t => /trong ngày/i.test(t.duration || ''));
  }}

  const rows = pool
    .map(tour => ({{ tour, date: typeof upcomingDepartures === 'function' ? upcomingDepartures(tour, 1)[0] : '' }}))
    .filter(item => item.date)
    .sort((a, b) => parseVnDate(a.date) - parseVnDate(b.date))
    .slice(0, 7);

  container.innerHTML = rows.map(({{ tour, date }}) => {{
    const [day, month] = date.split('/');
    const wd = vnWeekday(date);
    const href = `tours/${{tour.slug}}.html?date=${{vnDateToIso(date)}}#booking`;
    const priceClean = tour.priceNum ? formatCurrency(tour.priceNum) : tour.price.replace('/người', '');

    return `
      <a
        href="${{href}}"
        class="ledger-row py-4 sm:py-5 px-2 sm:px-4 -mx-2 sm:-mx-4 rounded-xl grid grid-cols-12 gap-3 sm:gap-4 items-center group"
      >
        <!-- Date & Weekday -->
        <div class="col-span-3 sm:col-span-2 flex items-baseline gap-2">
          <span class="font-mono-tech text-base sm:text-lg font-extrabold text-amber-300">${{day}}/${{month}}</span>
          <span class="font-mono-tech text-xs text-emerald-200/80">${{wd}}</span>
        </div>

        <!-- Route Title & Location -->
        <div class="col-span-9 sm:col-span-5 min-w-0">
          <div class="flex items-center gap-2">
            <span class="font-mono-tech text-xs font-bold text-emerald-300 shrink-0">${{escapeHtml(tour.code)}}</span>
            <h3 class="font-display text-base sm:text-lg font-bold text-white group-hover:text-amber-200 transition-colors truncate">
              ${{escapeHtml(tour.title)}}
            </h3>
          </div>
          <p class="text-xs text-emerald-100/75 truncate mt-0.5">
            ${{escapeHtml(tour.location)}} · ${{escapeHtml(tour.duration)}}
          </p>
        </div>

        <!-- Difficulty (Desktop) -->
        <div class="hidden sm:flex sm:col-span-2 items-center gap-2">
          ${{difficultyBarsHtml(tour.difficultyLevel, true)}}
          <span class="font-mono-tech text-xs text-emerald-100/80">${{tour.difficultyLevel}}/5</span>
        </div>

        <!-- Price & Arrow -->
        <div class="col-span-12 sm:col-span-3 flex items-center justify-between sm:justify-end gap-4 pt-1 sm:pt-0 pl-[25%] sm:pl-0">
          <span class="font-mono-tech text-sm sm:text-base font-extrabold text-white">${{priceClean}}</span>
          <span class="inline-flex items-center gap-1 text-xs sm:text-sm font-bold text-amber-300 whitespace-nowrap">
            <span>Giữ chỗ</span>
            <i data-lucide="arrow-right" class="ledger-arrow w-4 h-4"></i>
          </span>
        </div>
      </a>
    `;
  }}).join('');

  initLucideIcons();
}}

// ==========================================
// FULL SCHEDULE MODAL (ALL 20 TOURS)
// ==========================================
window.openScheduleModal = function() {{
  const modal = document.getElementById('schedule-modal');
  const list = document.getElementById('schedule-modal-list');
  if (!modal || !list) return;

  const entries = [];
  TOURS_DATA.forEach(tour => {{
    const nextDates = typeof upcomingDepartures === 'function' ? upcomingDepartures(tour, 2) : [];
    nextDates.forEach(date => {{
      entries.push({{ tour, date, ts: parseVnDate(date).getTime() }});
    }});
  }});
  entries.sort((a, b) => a.ts - b.ts);

  list.innerHTML = entries.slice(0, 26).map(({{ tour, date }}) => {{
    const [day, month] = date.split('/');
    const href = `tours/${{tour.slug}}.html?date=${{vnDateToIso(date)}}#booking`;
    const priceClean = tour.priceNum ? formatCurrency(tour.priceNum) : tour.price.replace('/người', '');
    return `
      <a href="${{href}}" class="py-3.5 px-2 hover:bg-paper rounded-xl flex items-center justify-between gap-3 transition-colors group">
        <div class="flex items-center gap-3 min-w-0 flex-1">
          <div class="w-14 shrink-0 font-mono-tech">
            <span class="block text-sm font-extrabold text-forest leading-none">${{day}}/${{month}}</span>
            <span class="block text-xs text-ink-secondary mt-0.5">${{vnWeekday(date)}}</span>
          </div>
          <div class="min-w-0 flex-1">
            <div class="flex items-center gap-1.5">
              <span class="font-mono-tech text-xs font-bold text-forest shrink-0">${{escapeHtml(tour.code)}}</span>
              <span class="font-bold text-sm text-ink group-hover:text-forest truncate">${{escapeHtml(tour.title)}}</span>
            </div>
            <p class="text-xs text-ink-secondary truncate mt-0.5">${{escapeHtml(tour.duration)}} · ${{escapeHtml(tour.location)}} · Độ khó ${{tour.difficultyLevel}}/5</p>
          </div>
        </div>
        <div class="text-right shrink-0">
          <span class="block font-mono-tech text-sm font-extrabold text-forest">${{priceClean}}</span>
          <span class="text-xs font-semibold text-forest group-hover:underline">Giữ chỗ →</span>
        </div>
      </a>
    `;
  }}).join('');

  modal.classList.remove('hidden');
  document.body.style.overflow = 'hidden';
  initLucideIcons();
}};

window.closeScheduleModal = function() {{
  const modal = document.getElementById('schedule-modal');
  if (modal && !modal.classList.contains('hidden')) {{
    modal.classList.add('hidden');
    document.body.style.overflow = '';
  }}
}};

// ==========================================
// QUICK BOOKING MODAL (HONEST ZALO / HOTLINE HANDOFF)
// ==========================================
function syncQuickBookingTour() {{
  const select = document.getElementById('qb-tour');
  const dateInput = document.getElementById('qb-date');
  const chips = document.getElementById('qb-date-chips');
  if (!select || !dateInput || !chips) return;

  const tour = TOURS_DATA.find(t => t.id === Number(select.value)) || TOURS_DATA[0];
  if (!tour) return;

  dateInput.min = todayIso();
  const upcoming = typeof upcomingDepartures === 'function' ? upcomingDepartures(tour, 4) : [];
  chips.innerHTML = '';

  if (upcoming.length) {{
    upcoming.forEach((vnDate, idx) => {{
      const iso = vnDateToIso(vnDate);
      const b = document.createElement('button');
      b.type = 'button';
      b.dataset.iso = iso;
      b.className = 'qb-chip rounded-full border border-hairline px-3 py-1.5 text-xs font-mono-tech font-semibold text-ink-secondary hover:border-forest hover:text-forest transition-colors cursor-pointer';
      b.textContent = vnDate;
      b.addEventListener('click', () => {{
        dateInput.value = iso;
        highlightQuickDateChip(iso);
      }});
      chips.appendChild(b);
      if (idx === 0 && !dateInput.value) dateInput.value = iso;
    }});
    highlightQuickDateChip(dateInput.value);
  }} else {{
    chips.innerHTML = '<p class="text-xs text-ink-secondary">Chọn ngày bạn mong muốn để leader sắp xếp đoàn.</p>';
  }}

  updateQuickBookingTotal();
}}

function highlightQuickDateChip(iso) {{
  document.querySelectorAll('#qb-date-chips .qb-chip').forEach(btn => {{
    const active = btn.dataset.iso === iso;
    btn.classList.toggle('bg-forest', active);
    btn.classList.toggle('text-white', active);
    btn.classList.toggle('border-forest', active);
    btn.classList.toggle('text-ink-secondary', !active);
    btn.classList.toggle('border-hairline', !active);
  }});
}}

function updateQuickBookingTotal() {{
  const select = document.getElementById('qb-tour');
  const paxInput = document.getElementById('qb-pax');
  const breakdownEl = document.getElementById('qb-breakdown');
  const totalEl = document.getElementById('qb-total');
  if (!select || !paxInput || !totalEl) return;

  const tour = TOURS_DATA.find(t => t.id === Number(select.value)) || TOURS_DATA[0];
  const pax = Math.min(40, Math.max(1, parseInt(paxInput.value, 10) || 1));
  const unit = tour ? (tour.priceNum || 0) : 0;
  if (breakdownEl) breakdownEl.textContent = `${{formatCurrency(unit)}} × ${{pax}} khách`;
  totalEl.textContent = formatCurrency(unit * pax);
}}

window.stepQuickPax = function(delta) {{
  const paxInput = document.getElementById('qb-pax');
  if (!paxInput) return;
  const current = parseInt(paxInput.value, 10) || 1;
  paxInput.value = String(Math.min(40, Math.max(1, current + delta)));
  updateQuickBookingTotal();
}};

window.openQuickBookingModal = function(tourId = null) {{
  const modal = document.getElementById('quick-booking-modal');
  const select = document.getElementById('qb-tour');
  const form = document.getElementById('quick-booking-form');
  const done = document.getElementById('quick-booking-done');
  const err = document.getElementById('qb-error');
  if (!modal || !select || !form) return;

  if (!select.options.length) {{
    select.innerHTML = TOURS_DATA.map(t =>
      `<option value="${{t.id}}">[${{escapeHtml(t.code)}}] ${{escapeHtml(t.title)}} — ${{escapeHtml(t.price.replace('/người', ''))}} (${{escapeHtml(t.duration)}})</option>`
    ).join('');
  }}

  if (tourId) select.value = String(tourId);
  const dateInput = document.getElementById('qb-date');
  if (dateInput) dateInput.value = '';
  if (err) err.classList.add('hidden');
  form.classList.remove('hidden');
  done?.classList.add('hidden');

  syncQuickBookingTour();
  modal.classList.remove('hidden');
  document.body.style.overflow = 'hidden';
  initLucideIcons();
}};

window.closeQuickBookingModal = function() {{
  const modal = document.getElementById('quick-booking-modal');
  if (modal && !modal.classList.contains('hidden')) {{
    modal.classList.add('hidden');
    document.body.style.overflow = '';
  }}
}};

function setupQuickBookingForm() {{
  const form = document.getElementById('quick-booking-form');
  const select = document.getElementById('qb-tour');
  const dateInput = document.getElementById('qb-date');
  const paxInput = document.getElementById('qb-pax');
  const err = document.getElementById('qb-error');
  const done = document.getElementById('quick-booking-done');
  if (!form || !select) return;

  select.addEventListener('change', () => {{
    if (dateInput) dateInput.value = '';
    syncQuickBookingTour();
  }});
  dateInput?.addEventListener('change', () => highlightQuickDateChip(dateInput.value));
  paxInput?.addEventListener('input', updateQuickBookingTotal);

  form.addEventListener('submit', async (ev) => {{
    ev.preventDefault();
    const tour = TOURS_DATA.find(t => t.id === Number(select.value)) || TOURS_DATA[0];
    const dateVal = dateInput?.value || '';
    const today = todayIso();
    const name = (document.getElementById('qb-name')?.value || '').trim();
    const phone = (document.getElementById('qb-phone')?.value || '').trim();
    const pax = Math.min(40, Math.max(1, parseInt(paxInput?.value, 10) || 1));

    const problem =
      !dateVal ? 'Bạn chọn ngày dự kiến khởi hành nhé.' :
      dateVal < today ? 'Ngày khởi hành cần từ hôm nay trở đi.' :
      !name ? 'Bạn nhập họ tên để leader tiện xưng hô nhé.' :
      !/^(\\+84|0)[0-9 .]{{8,12}}$/.test(phone) ? 'Số điện thoại chưa đúng (ví dụ: 0965 983 302).' : '';

    if (problem) {{
      if (err) {{
        err.textContent = problem;
        err.classList.remove('hidden');
      }}
      return;
    }}
    err?.classList.add('hidden');

    const vnDate = dateVal.split('-').reverse().join('/');
    const msg = [
      `Đăng ký tư vấn tour: [${{tour.code}}] ${{tour.title}}`,
      `Ngày dự kiến đi: ${{vnDate}}`,
      `Số khách: ${{pax}}`,
      `Họ tên: ${{name}}`,
      `SĐT (Zalo): ${{phone}}`,
      `Chi phí tạm tính: ${{formatCurrency((tour.priceNum || 0) * pax)}}`
    ].join('\\n');

    let copied = false;
    try {{
      await navigator.clipboard.writeText(msg);
      copied = true;
    }} catch (_) {{}}

    if (done) {{
      done.innerHTML = `
        <div class="flex items-center gap-2.5 text-forest">
          <div class="w-9 h-9 rounded-full bg-mint-soft flex items-center justify-center shrink-0">
            <i data-lucide="check" class="w-5 h-5"></i>
          </div>
          <div>
            <p class="font-display font-extrabold text-ink text-base leading-tight">Còn một bước để giữ chỗ</p>
            <p class="text-xs text-ink-secondary">${{copied ? 'Nội dung đã sao chép sẵn vào bộ nhớ tạm.' : 'Sao chép nội dung bên dưới và gửi cho leader.'}}</p>
          </div>
        </div>
        <pre class="whitespace-pre-wrap rounded-2xl bg-paper border border-hairline p-4 text-xs text-ink font-sans leading-relaxed"></pre>
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
          <a href="https://zalo.me/${{HOTLINE}}" target="_blank" rel="noopener" class="block rounded-full bg-[#0068FF] hover:bg-[#0055D4] py-3 text-center text-sm font-bold text-white transition-colors">
            Mở Zalo &amp; Dán gửi ngay
          </a>
          <a href="tel:${{HOTLINE}}" class="block rounded-full border border-forest py-3 text-center text-sm font-bold text-forest hover:bg-mint-soft transition-colors">
            Gọi ${{HOTLINE_DISPLAY}}
          </a>
        </div>
        <div class="flex items-center justify-between pt-1 text-xs">
          <a href="tours/${{tour.slug}}.html?date=${{dateVal}}#route" class="text-forest font-bold hover:underline">Xem chi tiết cung đường →</a>
          <button type="button" id="qb-edit-btn" class="text-ink-secondary hover:text-ink underline cursor-pointer">Sửa thông tin</button>
        </div>
      `;
      const pre = done.querySelector('pre');
      if (pre) pre.textContent = msg;
      done.querySelector('#qb-edit-btn')?.addEventListener('click', () => {{
        done.classList.add('hidden');
        form.classList.remove('hidden');
      }});
      form.classList.add('hidden');
      done.classList.remove('hidden');
      initLucideIcons();
    }}

    if (copied) {{
      showToast('Đã sao chép yêu cầu', 'Mở Zalo và dán tin nhắn để leader xác nhận giữ chỗ cho bạn.', 'success');
    }}
  }});
}}

// ==========================================
// WISHLIST & DRAWER
// ==========================================
window.toggleWishlist = function(tourId, event) {{
  if (event) {{
    event.preventDefault();
    event.stopPropagation();
  }}

  if (wishlist.has(tourId)) {{
    wishlist.delete(tourId);
    showToast('Đã bỏ lưu', 'Hành trình đã được gỡ khỏi danh sách quan tâm.', 'info');
  }} else {{
    wishlist.add(tourId);
    showToast('Đã lưu cung đường', 'Mở biểu tượng trái tim trên thanh đầu trang để xem & gửi Zalo.', 'success');
  }}

  try {{ localStorage.setItem('dicunggio_wishlist', JSON.stringify([...wishlist])); }} catch (_) {{}}
  updateWishlistBadges();
  renderTours();
  if (!document.getElementById('wishlist-drawer')?.classList.contains('translate-x-full')) {{
    openWishlistDrawer();
  }}
}};

function updateWishlistBadges() {{
  const count = wishlist.size;
  document.querySelectorAll('.wishlist-counter-badge').forEach(el => {{
    el.textContent = count;
    el.classList.toggle('hidden', count === 0);
  }});
}}

window.copySavedToursForZalo = function() {{
  const likedTours = TOURS_DATA.filter(t => wishlist.has(t.id));
  if (!likedTours.length) return;
  const lines = ['Xin chào Đi Cùng Gió, mình đang quan tâm các cung đường sau:'].concat(
    likedTours.map((t, i) => `${{i + 1}}. [${{t.code}}] ${{t.title}} (${{t.duration}} — ${{t.price}})`)
  );
  if (navigator.clipboard?.writeText) {{
    navigator.clipboard.writeText(lines.join('\\n')).then(() => {{
      showToast('Đã sao chép danh sách', 'Dán trực tiếp vào khung chat Zalo để được tư vấn nhanh.', 'success');
    }}).catch(() => {{}});
  }}
}};

window.openWishlistDrawer = function() {{
  const drawer = document.getElementById('wishlist-drawer');
  const list = document.getElementById('wishlist-items-container');
  if (!drawer || !list) return;

  const likedTours = TOURS_DATA.filter(t => wishlist.has(t.id));
  if (likedTours.length === 0) {{
    list.innerHTML = `
      <div class="py-12 text-center space-y-3">
        <div class="w-12 h-12 rounded-full bg-paper text-ink-secondary mx-auto flex items-center justify-center">
          <i data-lucide="heart" class="w-5 h-5"></i>
        </div>
        <p class="text-sm text-ink-secondary">Bạn chưa lưu cung đường nào.</p>
        <button type="button" onclick="closeWishlistDrawer()" class="px-5 py-2.5 rounded-full bg-forest text-white text-xs font-bold hover:bg-forest-dark cursor-pointer">
          Khám phá các cung đường
        </button>
      </div>
    `;
  }} else {{
    list.innerHTML = likedTours.map(t => `
      <div class="flex items-center gap-3 p-3 bg-paper rounded-2xl border border-hairline">
        <a href="tours/${{t.slug}}.html" class="shrink-0">
          <img src="${{t.image}}" alt="${{escapeHtml(t.title)}}" class="w-16 h-16 rounded-xl object-cover" />
        </a>
        <div class="flex-1 min-w-0">
          <a href="tours/${{t.slug}}.html" class="font-bold text-sm text-ink hover:text-forest truncate block">${{escapeHtml(t.title)}}</a>
          <span class="text-xs text-ink-secondary block mt-0.5 truncate">${{escapeHtml(t.location)}} · ${{escapeHtml(t.duration)}}</span>
          <span class="font-mono-tech text-xs font-extrabold text-forest mt-1 block">${{escapeHtml(t.price)}}</span>
        </div>
        <div class="flex flex-col gap-1.5 shrink-0">
          <a href="tours/${{t.slug}}.html#booking" class="w-8 h-8 rounded-lg bg-white border border-hairline text-forest hover:bg-forest hover:text-white flex items-center justify-center transition-colors" title="Xem chi tiết">
            <i data-lucide="arrow-up-right" class="w-4 h-4"></i>
          </a>
          <button type="button" onclick="toggleWishlist(${{t.id}}, event)" class="w-8 h-8 rounded-lg bg-white border border-hairline text-rose-600 hover:bg-rose-50 flex items-center justify-center transition-colors cursor-pointer" title="Bỏ lưu" aria-label="Bỏ lưu ${{escapeHtml(t.title)}}">
            <i data-lucide="trash-2" class="w-4 h-4"></i>
          </button>
        </div>
      </div>
    `).join('');
  }}

  drawer.classList.remove('translate-x-full');
  document.getElementById('drawer-overlay')?.classList.remove('hidden');
  document.body.style.overflow = 'hidden';
  initLucideIcons();
}};

window.closeWishlistDrawer = function() {{
  document.getElementById('wishlist-drawer')?.classList.add('translate-x-full');
  document.getElementById('drawer-overlay')?.classList.add('hidden');
  document.body.style.overflow = '';
}};

// ==========================================
// INSTANT SEARCH MODAL
// ==========================================
window.openSearchModal = function() {{
  const modal = document.getElementById('search-modal');
  const input = document.getElementById('search-modal-input');
  if (!modal) return;
  modal.classList.remove('hidden');
  document.body.style.overflow = 'hidden';
  if (input) {{
    input.value = '';
    renderSearchResults('');
    setTimeout(() => input.focus(), 40);
  }}
}};

window.closeSearchModal = function() {{
  const modal = document.getElementById('search-modal');
  if (modal && !modal.classList.contains('hidden')) {{
    modal.classList.add('hidden');
    document.body.style.overflow = '';
  }}
}};

window.handleLiveSearch = function(query) {{
  renderSearchResults(query.trim());
}};

function renderSearchResults(q) {{
  const container = document.getElementById('search-results-container');
  if (!container) return;

  if (!q) {{
    const quick = TOURS_DATA.filter(t => t.isFeatured).slice(0, 4);
    container.innerHTML = `
      <p class="text-xs font-bold uppercase tracking-wider text-ink-secondary px-2 pb-1">Cung đường được chọn nhiều nhất</p>
      ${{quick.map(t => `
        <a href="tours/${{t.slug}}.html" class="flex items-center gap-3 p-2.5 rounded-xl hover:bg-paper transition-colors">
          <img src="${{t.image}}" alt="${{escapeHtml(t.title)}}" class="w-12 h-12 rounded-xl object-cover shrink-0" />
          <div class="flex-1 min-w-0">
            <h4 class="font-bold text-sm text-ink truncate">${{escapeHtml(t.title)}}</h4>
            <span class="text-xs text-ink-secondary truncate block">${{escapeHtml(t.location)}} · ${{escapeHtml(t.duration)}}</span>
          </div>
          <span class="font-mono-tech text-xs font-extrabold text-forest shrink-0">${{escapeHtml(t.price.replace('/người', ''))}}</span>
        </a>
      `).join('')}}
    `;
    return;
  }}

  const fq = foldText(q);
  const results = TOURS_DATA.filter(t =>
    foldText([t.title, t.location, t.description, t.shortSummary, t.code].join(' ')).includes(fq)
  );

  if (!results.length) {{
    container.innerHTML = `<p class="py-8 text-center text-sm text-ink-secondary">Không tìm thấy cung đường nào khớp với “<strong>${{escapeHtml(q)}}</strong>”.</p>`;
    return;
  }}

  container.innerHTML = results.map(t => `
    <a href="tours/${{t.slug}}.html" class="flex items-center gap-3 p-2.5 rounded-xl hover:bg-paper transition-colors">
      <img src="${{t.image}}" alt="${{escapeHtml(t.title)}}" class="w-12 h-12 rounded-xl object-cover shrink-0" />
      <div class="flex-1 min-w-0">
        <div class="flex items-center gap-1.5">
          <span class="font-mono-tech text-xs font-bold text-forest">${{escapeHtml(t.code)}}</span>
          <h4 class="font-bold text-sm text-ink truncate">${{escapeHtml(t.title)}}</h4>
        </div>
        <span class="text-xs text-ink-secondary truncate block mt-0.5">${{escapeHtml(t.location)}} · ${{escapeHtml(t.duration)}}</span>
      </div>
      <span class="font-mono-tech text-xs font-extrabold text-forest shrink-0">${{escapeHtml(t.price.replace('/người', ''))}}</span>
    </a>
  `).join('');
}}

// ==========================================
// POLICY MODAL, MOBILE NAV, KEYBOARD, BACK TO TOP, TOAST
// ==========================================
window.openPolicyModal = function() {{
  const modal = document.getElementById('policy-modal');
  if (!modal) return;
  modal.classList.remove('hidden');
  document.body.style.overflow = 'hidden';
  initLucideIcons();
}};

window.closePolicyModal = function() {{
  const modal = document.getElementById('policy-modal');
  if (modal && !modal.classList.contains('hidden')) {{
    modal.classList.add('hidden');
    document.body.style.overflow = '';
  }}
}};

function setupMobileNav() {{
  const drawer = document.getElementById('mobile-nav-drawer');
  const backdrop = document.getElementById('mobile-nav-backdrop');
  const openBtn = document.getElementById('mobile-menu-btn');
  if (!drawer || !backdrop || !openBtn) return;

  const toggle = (open) => {{
    drawer.classList.toggle('-translate-x-full', !open);
    backdrop.classList.toggle('hidden', !open);
    document.body.classList.toggle('overflow-hidden', open);
    openBtn.setAttribute('aria-expanded', String(open));
  }};
  window.closeMobileNav = () => toggle(false);
  openBtn.setAttribute('aria-controls', 'mobile-nav-drawer');
  openBtn.addEventListener('click', () => toggle(true));
  document.getElementById('mobile-menu-close')?.addEventListener('click', () => toggle(false));
  backdrop.addEventListener('click', () => toggle(false));
  drawer.querySelectorAll('a[href^="#"]').forEach(a => a.addEventListener('click', () => toggle(false)));
}}

function setupGlobalKeyboard() {{
  document.addEventListener('keydown', (e) => {{
    if (e.key === 'Escape') {{
      window.closeMobileNav?.();
      window.closeSearchModal?.();
      window.closeWishlistDrawer?.();
      window.closeQuickBookingModal?.();
      window.closeScheduleModal?.();
      window.closePolicyModal?.();
      return;
    }}
    const tag = (document.activeElement?.tagName || '').toLowerCase();
    const isTyping = tag === 'input' || tag === 'textarea' || tag === 'select' || document.activeElement?.isContentEditable;
    if ((e.key === '/' && !isTyping) || ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k')) {{
      e.preventDefault();
      window.openSearchModal?.();
    }}
  }});
}}

function setupBackToTop() {{
  const btn = document.getElementById('back-to-top');
  if (!btn) return;
  let ticking = false;
  const sync = () => {{
    btn.classList.toggle('visible', window.scrollY > 420);
    ticking = false;
  }};
  window.addEventListener('scroll', () => {{
    if (!ticking) {{
      requestAnimationFrame(sync);
      ticking = true;
    }}
  }}, {{ passive: true }});
  btn.addEventListener('click', () => {{
    window.scrollTo({{ top: 0, behavior: prefersReducedMotion() ? 'auto' : 'smooth' }});
  }});
  sync();
}}

function setupScrollSpy() {{
  const sections = document.querySelectorAll('section[id], main[id], footer[id]');
  const navLinks = document.querySelectorAll('.nav-link');
  let ticking = false;

  const sync = () => {{
    let current = '';
    const pos = window.scrollY + 220;
    sections.forEach(s => {{
      if (pos >= s.offsetTop && pos < s.offsetTop + s.offsetHeight) {{
        current = s.id;
      }}
    }});
    navLinks.forEach(link => {{
      const href = link.getAttribute('href');
      if (href && href.startsWith('#')) {{
        link.classList.toggle('active', href.slice(1) === current);
      }}
    }});
    ticking = false;
  }};

  window.addEventListener('scroll', () => {{
    if (!ticking) {{
      requestAnimationFrame(sync);
      ticking = true;
    }}
  }}, {{ passive: true }});
}}

function showToast(title, message, type = 'info') {{
  const host = document.getElementById('toast-container') || document.body;
  const toast = document.createElement('div');
  toast.setAttribute('role', 'status');
  toast.className = 'toast-slide-in max-w-sm w-full p-4 rounded-2xl bg-white shadow-xl border border-hairline flex items-start gap-3 pointer-events-auto transition-all duration-200';

  const icon = type === 'success'
    ? '<i data-lucide="check-circle-2" class="w-5 h-5 text-forest shrink-0 mt-0.5"></i>'
    : type === 'error'
    ? '<i data-lucide="alert-circle" class="w-5 h-5 text-rose-600 shrink-0 mt-0.5"></i>'
    : '<i data-lucide="info" class="w-5 h-5 text-forest shrink-0 mt-0.5"></i>';

  toast.innerHTML = `
    ${{icon}}
    <div class="flex-1 min-w-0">
      <p class="font-bold text-xs text-ink">${{escapeHtml(title)}}</p>
      <p class="text-xs text-ink-secondary mt-0.5 leading-snug">${{escapeHtml(message)}}</p>
    </div>
    <button type="button" onclick="this.parentElement.remove()" aria-label="Đóng thông báo" class="text-ink-secondary hover:text-ink p-1 cursor-pointer">
      <i data-lucide="x" class="w-4 h-4"></i>
    </button>
  `;

  host.appendChild(toast);
  initLucideIcons();
  setTimeout(() => {{
    toast.style.opacity = '0';
    toast.style.transform = 'translateX(20px)';
    setTimeout(() => toast.remove(), 220);
  }}, 3600);
}}
"""

with open('assets/js/main.js', 'w', encoding='utf-8', newline='\n') as f:
    f.write(js_content)

print("assets/js/main.js generated successfully!")
