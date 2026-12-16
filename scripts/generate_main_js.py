import json, sys
sys.stdout.reconfigure(encoding='utf-8')

# Load the comprehensive 20 tours from scripts/parsed_tours.json
with open('scripts/parsed_tours.json', 'r', encoding='utf-8') as f:
    tours_data = json.load(f)

# trail only feeds the tour pages (build_tour_pages.py), not the homepage
tours_json_str = json.dumps([{k: v for k, v in t.items() if k != "trail"} for t in tours_data], ensure_ascii=False, indent=2)


js_content = f"""/**
 * DI CUNG GIO - Main Interactive Controller
 * Inspiring modern trekking experience (inspired by gianglangthang.vn)
 * Zero-build vanilla ES6+ architecture
 */

// ==========================================
// 1. TOUR DATA REPOSITORY (ALL 20 TOURS)
// ==========================================
const TOURS_DATA = {tours_json_str};

// ==========================================
// 2. DEPARTURE SCHEDULE: tours shown in the sidebar; dates come from upcomingDepartures() (departures.js)
// ==========================================
const SCHEDULE_TOUR_IDS = [2, 1, 3, 5, 4];

// ==========================================
// 3. REVIEWS & TESTIMONIALS DATA
// ==========================================
const TESTIMONIALS_DATA = [
  {{
    id: 1,
    name: 'Nguyễn Thu Hà',
    role: 'Trekking Tà Xùa – Săn mây',
    verified: true,
    avatar: 'assets/images/avatar-ha.jpg',
    comment: 'Cung đường sống lưng khủng long Tà Xùa đẹp nín thở, hướng dẫn viên nhiệt tình, đồ ăn ngon. Cảm ơn Trekking Đi Cùng Gió đã cho mình một hành trình thật đáng nhớ!',
    rating: 5,
    date: '18/10/2026'
  }},
  {{
    id: 2,
    name: 'Lê Minh Đức',
    role: 'Trekking Yên Tử – Chùa Đồng',
    verified: true,
    avatar: 'assets/images/avatar-duc.jpg',
    comment: 'Lần đầu leo bộ Yên Tử mà được chạm tay vào Chùa Đồng lúc bình minh mây ngàn. Anh em leader chăm sóc chu đáo, huy chương gỗ độc quyền kỷ niệm rất đẹp.',
    rating: 5,
    date: '12/10/2026'
  }},
  {{
    id: 3,
    name: 'Trần Thị Mai',
    role: 'Kỳ Quan San – Đỉnh núi hùng vĩ',
    verified: true,
    avatar: 'assets/images/avatar-mai.jpg',
    comment: 'Đỉnh Kỳ Quan San quả thực xứng danh ngọn núi kỳ vĩ. Bình minh Đồi Muối biển mây bạt ngàn vượt xa mọi sự tưởng tượng. Đi Cùng Gió tổ chức cực kỳ chuyên nghiệp!',
    rating: 5,
    date: '05/10/2026'
  }}
];

// ==========================================
// 4. APP STATE
// ==========================================
let currentCategory = 'all';
let currentDifficulty = 'all';
let currentDuration = 'all';
let currentSort = 'popular';
let searchKeyword = '';
let showAllTours = false;

let heroCurrentIndex = 0;
let heroSlideTimer = null;

// Load Wishlist from LocalStorage
let wishlist = new Set();
try {{
  const savedWishlist = localStorage.getItem('dicunggio_wishlist');
  if (savedWishlist) {{
    wishlist = new Set(JSON.parse(savedWishlist));
  }}
}} catch (e) {{
  console.warn('LocalStorage error:', e);
}}

// ==========================================
// 5. INITIALIZATION ON DOM READY
// ==========================================
function initApp() {{
  initHeroSlider();
  renderTours();
  renderSchedule();
  setupCategoryFilter();
  setupScrollSpy();
  setupScrollReveal();
  updateWishlistBadges();
  setupMobileNav();
  initLucideIcons();
}}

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
  openBtn.setAttribute('aria-controls', 'mobile-nav-drawer');
  openBtn.addEventListener('click', () => toggle(true));
  document.getElementById('mobile-menu-close')?.addEventListener('click', () => toggle(false));
  backdrop.addEventListener('click', () => toggle(false));
  drawer.querySelectorAll('a[href^="#"]').forEach(a => a.addEventListener('click', () => toggle(false)));
  document.addEventListener('keydown', (e) => {{ if (e.key === 'Escape') toggle(false); }});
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

// Utility: format number to Vietnamese currency VND
function formatCurrency(amount) {{
  return new Intl.NumberFormat('vi-VN').format(amount) + 'đ';
}}

// ==========================================
// 6. HERO MULTI-SLIDE CONTROLLER (KEN BURNS)
// ==========================================
function initHeroSlider() {{
  const slides = document.querySelectorAll('.hero-slide');
  const dots = document.querySelectorAll('.hero-dot');
  if (!slides.length) return;

  function showSlide(index) {{
    slides.forEach((slide, i) => {{
      if (i === index) {{
        slide.classList.add('active');
      }} else {{
        slide.classList.remove('active');
      }}
    }});

    dots.forEach((dot, i) => {{
      if (i === index) {{
        dot.classList.add('active');
        dot.classList.remove('opacity-60');
      }} else {{
        dot.classList.remove('active');
        dot.classList.add('opacity-60');
      }}
    }});

    heroCurrentIndex = index;
  }}

  window.prevHeroSlide = function() {{
    let newIndex = heroCurrentIndex - 1;
    if (newIndex < 0) newIndex = slides.length - 1;
    showSlide(newIndex);
    resetHeroTimer();
  }};

  window.nextHeroSlide = function() {{
    let newIndex = (heroCurrentIndex + 1) % slides.length;
    showSlide(newIndex);
    resetHeroTimer();
  }};

  window.goToHeroSlide = function(index) {{
    showSlide(index);
    resetHeroTimer();
  }};

  function resetHeroTimer() {{
    if (heroSlideTimer) clearInterval(heroSlideTimer);
    heroSlideTimer = setInterval(() => {{
      window.nextHeroSlide();
    }}, 6500);
  }}

  resetHeroTimer();
}}

// ==========================================
// 7. RENDER TOURS (SMART TREKKING FILTER & CARDS)
// ==========================================
function renderTours(category = currentCategory) {{
  const container = document.getElementById('tour-grid-container');
  if (!container) return;

  currentCategory = category;
  let filtered = [...TOURS_DATA];

  // 1. Category filter
  if (currentCategory !== 'all') {{
    filtered = filtered.filter(t => t.category === currentCategory || t.subCategory === currentCategory);
  }}

  // 2. Difficulty filter
  if (currentDifficulty === 'easy') {{
    filtered = filtered.filter(t => (t.difficultyLevel || 2) <= 2);
  }} else if (currentDifficulty === 'medium') {{
    filtered = filtered.filter(t => t.difficultyLevel === 3);
  }} else if (currentDifficulty === 'hard') {{
    filtered = filtered.filter(t => (t.difficultyLevel || 3) >= 4);
  }}

  // 3. Duration filter
  if (currentDuration === 'day') {{
    filtered = filtered.filter(t => (t.duration || '').toLowerCase().includes('trong ngày'));
  }} else if (currentDuration === '2d1n') {{
    filtered = filtered.filter(t => (t.duration || '').toLowerCase().includes('2 ngày'));
  }} else if (currentDuration === '3d2n') {{
    filtered = filtered.filter(t => (t.duration || '').toLowerCase().includes('3 ngày'));
  }}

  // 4. Keyword search
  if (searchKeyword) {{
    filtered = filtered.filter(t => {{
      const haystack = foldText([t.title, t.location, t.shortSummary, t.code, t.altitude].join(' '));
      return haystack.includes(foldText(searchKeyword));
    }});
  }}

  // 5. Sorting
  if (currentSort === 'price-asc') {{
    filtered.sort((a, b) => (a.priceNum || 0) - (b.priceNum || 0));
  }} else if (currentSort === 'price-desc') {{
    filtered.sort((a, b) => (b.priceNum || 0) - (a.priceNum || 0));
  }} else if (currentSort === 'altitude-desc') {{
    const parseAlt = (s) => parseInt((s || '').replace(/\\D/g, '') || '0', 10);
    filtered.sort((a, b) => parseAlt(b.altitude) - parseAlt(a.altitude));
  }} else {{
    // popular: featured first, then reviews desc
    filtered.sort((a, b) => {{
      if (a.isFeatured && !b.isFeatured) return -1;
      if (!a.isFeatured && b.isFeatured) return 1;
      return (b.reviews || 0) - (a.reviews || 0);
    }});
  }}

  // UI Count & Reset Button
  const countEl = document.getElementById('filter-result-count');
  const resetBtn = document.getElementById('filter-reset-btn');
  const hasActiveFilters = currentCategory !== 'all' || currentDifficulty !== 'all' || currentDuration !== 'all' || currentSort !== 'popular' || searchKeyword !== '';

  if (resetBtn) {{
    if (hasActiveFilters || showAllTours) {{
      resetBtn.classList.remove('hidden');
      resetBtn.classList.add('inline-flex');
    }} else {{
      resetBtn.classList.add('hidden');
      resetBtn.classList.remove('inline-flex');
    }}
  }}

  // Display limited or full
  let displayTours = filtered;
  if (!hasActiveFilters && !showAllTours) {{
    displayTours = filtered.slice(0, 4);
    if (countEl) countEl.textContent = `Hiển thị 4 tour tiêu biểu (${{filtered.length}} tour có sẵn)`;
  }} else {{
    if (countEl) countEl.textContent = `Tìm thấy ${{filtered.length}} hành trình phù hợp`;
  }}

  // Empty state if 0 tours found
  if (displayTours.length === 0) {{
    container.innerHTML = `
      <div class="col-span-full py-12 px-6 text-center bg-white rounded-2xl border border-gray-100 space-y-4">
        <div class="w-16 h-16 mx-auto rounded-full bg-emerald-50 text-forest flex items-center justify-center">
          <i data-lucide="compass" class="w-8 h-8 text-forest"></i>
        </div>
        <h4 class="text-base font-bold text-gray-900">Không tìm thấy cung đường phù hợp</h4>
        <p class="text-xs text-gray-500 max-w-md mx-auto">
          Hãy thử nới lỏng bộ lọc hoặc tìm kiếm với từ khóa khác (ví dụ: Tà Xùa, Yên Tử, Fansipan, Kỳ Quan San...).
        </p>
        <button 
          type="button" 
          onclick="resetTourFilters()" 
          class="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl bg-forest text-white text-xs font-bold hover:bg-forest/90 transition-all cursor-pointer"
        >
          <i data-lucide="rotate-ccw" class="w-3.5 h-3.5"></i>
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
    
    // Clean distance string
    let shortDist = (tour.trekDistance || '12km').replace(/Khoảng\\s*/gi, '').split('(')[0].trim();
    if (shortDist.length > 13) shortDist = shortDist.substring(0, 11) + '...';

    return `
      <div class="tour-card bg-white rounded-2xl overflow-hidden border border-gray-100 shadow-sm hover:shadow-md transition-all duration-300 flex flex-col h-full justify-between group">
        
        <!-- Tour Image Container -->
        <div class="relative overflow-hidden aspect-[4/3] bg-gray-100 cursor-pointer shrink-0" onclick="openTourDetailModal(${{tour.id}})">
          <img 
            src="${{tour.image}}" 
            alt="${{tour.title}}" 
            loading="lazy" 
            onerror="this.onerror=null; this.src='assets/images/tour-yen-tu.jpg';"
            class="tour-card-image w-full h-full object-cover transition-transform duration-500 group-hover:scale-108"
          />
          
          <!-- Category & Altitude Badges (Top Left Corner) -->
          <div class="absolute top-2.5 left-2.5 z-10 flex items-center gap-1.5 max-w-[calc(100%-46px)] flex-wrap">
            <span class="backdrop-blur-md bg-[#1E4D3B]/90 text-white text-[10.5px] font-bold px-2 py-0.5 rounded-full shadow-sm truncate">
              ${{tour.badge}}
            </span>
            <span class="backdrop-blur-md bg-black/65 text-emerald-200 text-[10px] font-bold px-2 py-0.5 rounded-md shadow-sm shrink-0">
              ${{tour.altitudeBadge || '⛰️ ' + tour.altitude}}
            </span>
          </div>

          <!-- Wishlist Heart Button (Top Right Corner) -->
          <button 
            type="button" 
            onclick="toggleWishlist(${{tour.id}}, event)" 
            title="${{isLiked ? 'Bỏ yêu thích' : 'Lưu tour yêu thích'}}"
            class="heart-btn absolute top-2.5 right-2.5 z-20 w-7 h-7 rounded-full bg-white/85 backdrop-blur-md flex items-center justify-center text-gray-700 hover:text-red-500 hover:bg-white transition-all shadow-sm ${{isLiked ? 'active' : ''}}"
          >
            <i data-lucide="heart" class="w-3.5 h-3.5 transition-colors ${{isLiked ? 'fill-red-500 text-red-500' : ''}}"></i>
          </button>

          <!-- Fast Spec Bar: Difficulty & Distance (Bottom Left Corner) -->
          <div class="absolute bottom-2.5 left-2.5 z-10">
            <span class="backdrop-blur-md bg-black/65 text-white text-[10.5px] font-semibold px-2.5 py-1 rounded-md shadow-sm flex items-center gap-1.5">
              <span class="text-amber-300 font-bold">⚡ Độ khó: ${{tour.difficultyLevel || 3}}/5</span>
              <span class="text-white/40">•</span>
              <span class="text-emerald-300 font-bold">🥾 ${{shortDist}}</span>
            </span>
          </div>

          <!-- Real Photo indicator (Bottom Right Corner) -->
          ${{tour.gallery && tour.gallery.length > 0 ? `
            <div class="absolute bottom-2.5 right-2.5 z-10">
              <span class="backdrop-blur-md bg-black/65 text-white text-[10px] font-medium px-2 py-0.5 rounded-md shadow-sm flex items-center gap-1">
                <i data-lucide="camera" class="w-3 h-3 text-emerald-300"></i>
                <span>${{tour.gallery.length}} ảnh</span>
              </span>
            </div>
          ` : ''}}

          <!-- Hover Overlay -->
          <div class="absolute inset-0 backdrop-blur-[2px] bg-black/45 opacity-0 group-hover:opacity-100 transition-opacity duration-300 flex flex-col items-center justify-center p-3 text-center pointer-events-none">
            <span class="px-3.5 py-1.5 rounded-full bg-white text-forest text-xs font-bold shadow-lg transform translate-y-2 group-hover:translate-y-0 transition-transform duration-300 flex items-center gap-1.5">
              <i data-lucide="compass" class="w-3.5 h-3.5 text-forest"></i>
              <span>Xem chi tiết tour</span>
            </span>
            <p class="text-[11px] text-white/95 font-medium mt-2 drop-shadow-sm px-2 leading-snug">
              📍 Lộ trình • Lịch sử • Chính sách hoàn hủy
            </p>
          </div>
        </div>

        <!-- Tour Body Content -->
        <div class="p-3.5 flex flex-col flex-1 justify-between">
          <div>
            <!-- Meta Details: Location & History Story Button -->
            <div class="flex items-center justify-between text-[11px] text-gray-500 mb-2 gap-2 h-5">
              <span class="flex items-center gap-1 min-w-0 flex-1 truncate">
                <i data-lucide="map-pin" class="w-3 h-3 text-forest shrink-0"></i>
                <span class="truncate font-medium text-gray-600">${{tour.location}}</span>
              </span>
              <button 
                type="button" 
                onclick="openTourDetailModal(${{tour.id}}, 2); event.stopPropagation();" 
                class="inline-flex items-center gap-1 text-[10.5px] font-bold text-forest hover:text-forest-dark bg-emerald-50/90 hover:bg-emerald-100 px-1.5 py-0.5 rounded transition-colors shrink-0 whitespace-nowrap cursor-pointer"
                title="Xem lịch sử & câu chuyện địa danh"
              >
                <i data-lucide="book-open" class="w-3 h-3 text-forest shrink-0"></i>
                <span>Câu chuyện</span>
              </button>
            </div>

            <!-- Title: Locked to h-[40px] for consistent 2-line alignment -->
            <h3 
              class="font-bold text-gray-900 text-[13.5px] leading-snug line-clamp-2 h-[40px] tracking-tight group-hover:text-forest transition-colors cursor-pointer" 
              title="${{tour.title}}"
            >
              <a href="tours/${{tour.slug}}.html">${{tour.title}}</a>
            </h3>

            <!-- 1-line / 2-line Short Summary Description: Locked to h-[36px] -->
            <p class="text-xs text-gray-600 line-clamp-2 mt-1 mb-2 leading-relaxed h-[36px]" title="${{tour.shortSummary || tour.description}}">
              ${{tour.shortSummary || tour.description}}
            </p>

            <!-- Commitment Tag & Schedule: Locked to h-6 -->
            <div class="flex items-center gap-1.5 mb-2.5 h-6">
              <span class="px-2 py-0.5 rounded-md bg-emerald-50 text-forest text-[10px] font-bold border border-emerald-100/80 flex items-center gap-1 shrink-0">
                <i data-lucide="check" class="w-3 h-3 text-forest"></i>
                <span>${{tour.minPax}}</span>
              </span>
              <span class="text-[10px] text-gray-500 font-medium truncate flex-1" title="${{tour.departureFrequency}}">
                ${{tour.departureFrequency}}
              </span>
            </div>

            <!-- Price & Duration: Clearly separated to prevent text collision -->
            <div class="flex items-center justify-between gap-2 pt-2 border-t border-gray-100/90">
              <div class="flex flex-col min-w-0">
                <span class="text-[9.5px] text-gray-400 font-semibold uppercase tracking-wider">Trọn gói từ</span>
                <div class="flex items-baseline gap-0.5">
                  <span class="text-[15px] xl:text-[16px] font-black text-[#1E4D3B] tracking-tight leading-none">
                    ${{displayPrice}}
                  </span>
                  <span class="text-[10px] text-gray-500 font-normal">/khách</span>
                </div>
              </div>
              <div class="shrink-0 text-right">
                <span class="inline-block text-[10.5px] text-gray-600 font-medium bg-gray-100/80 px-2 py-0.5 rounded-md border border-gray-200/50 whitespace-nowrap">
                  ${{tour.duration}}
                </span>
              </div>
            </div>
          </div>

          <!-- Bottom: Rating & Direct Book Button: Laser-aligned horizontally -->
          <div class="mt-3 pt-3 border-t border-gray-100 flex items-center justify-between gap-1">
            <div class="flex items-center gap-1 shrink-0">
              <div class="flex text-amber-400">
                <i data-lucide="star" class="w-3 h-3 fill-amber-400 text-amber-400"></i>
                <i data-lucide="star" class="w-3 h-3 fill-amber-400 text-amber-400"></i>
                <i data-lucide="star" class="w-3 h-3 fill-amber-400 text-amber-400"></i>
                <i data-lucide="star" class="w-3 h-3 fill-amber-400 text-amber-400"></i>
                <i data-lucide="star" class="w-3 h-3 fill-amber-400 text-amber-400"></i>
              </div>
              <span class="text-[10.5px] text-gray-400 font-semibold">(${{tour.reviews || 120}})</span>
            </div>

            <button 
              type="button" 
              onclick="openSmartBookingModal(${{tour.id}}); event.stopPropagation();"
              class="btn-shine whitespace-nowrap px-3 py-1.5 rounded-lg bg-[#1E4D3B] text-white text-[11px] font-bold shrink-0 hover:bg-forest/90 hover:scale-102 active:scale-95 transition-all shadow-sm cursor-pointer flex items-center gap-1"
            >
              <span>Đăng ký ngay</span>
              <i data-lucide="arrow-right" class="w-3 h-3"></i>
            </button>
          </div>

        </div>

      </div>
    `;
  }}).join('');

  initLucideIcons();
}}

// ==========================================
// 8. RENDER DEPARTURE SCHEDULE (RIGHT 28%)
// ==========================================
function renderSchedule() {{
  const container = document.getElementById('schedule-list-container');
  if (!container) return;

  const items = SCHEDULE_TOUR_IDS
    .map(id => TOURS_DATA.find(t => t.id === id))
    .filter(Boolean)
    .map(tour => ({{ tour, date: upcomingDepartures(tour, 1)[0] }}))
    .filter(item => item.date)
    .sort((a, b) => parseVnDate(a.date) - parseVnDate(b.date));

  container.innerHTML = items.map(({{ tour, date }}) => {{
    const [day, month] = date.split('/');
    return `
      <div 
        onclick="openTourDetailModal(${{tour.id}})"
        class="schedule-row p-2.5 rounded-xl bg-gray-50/70 border border-gray-100/80 flex items-center justify-between gap-2.5 cursor-pointer group hover:bg-emerald-50/60 hover:border-emerald-200/80 hover:shadow-xs transition-all relative"
        title="Bấm để giữ chỗ hoặc xem lịch trình chi tiết"
      >
        <!-- Date Block -->
        <div class="flex items-center gap-2.5 min-w-0 flex-1">
          <div class="w-10 h-10 rounded-xl bg-[#1E4D3B] text-white flex flex-col items-center justify-center shadow-xs group-hover:scale-105 transition-transform shrink-0">
            <span class="text-sm font-black leading-none">${{day}}</span>
            <span class="text-[9px] font-bold uppercase tracking-wider text-emerald-200 mt-0.5">Th${{Number(month)}}</span>
          </div>

          <div class="min-w-0 flex-1">
            <div class="flex items-center gap-1.5">
              <span class="text-[9px] font-extrabold px-1.5 py-0.2 rounded bg-emerald-100 text-forest shrink-0">${{tour.code}}</span>
              <h4 class="text-xs font-bold text-gray-900 group-hover:text-forest transition-colors truncate" title="${{tour.title}}">
                ${{tour.title}}
              </h4>
            </div>
            <span class="text-[10.5px] text-gray-500 font-medium truncate block mt-0.5">${{tour.duration}} • Hà Nội</span>
          </div>
        </div>

        <!-- Price & Status Badge -->
        <div class="text-right shrink-0 pl-1.5 min-w-[75px]">
          <span class="block text-xs font-black text-[#1E4D3B] whitespace-nowrap">${{tour.price.replace('/người', '')}}</span>
          <span class="badge-seat badge-open text-[9.5px] inline-block mt-0.5 whitespace-nowrap">Nhận khách</span>
        </div>
      </div>
    `;
  }}).join('');

  initLucideIcons();
}}

// ==========================================
// 9. CATEGORY BAR & SMART FILTER CONTROLLERS
// ==========================================
function setupCategoryFilter() {{
  const items = document.querySelectorAll('.category-item');
  items.forEach(item => {{
    item.addEventListener('click', (e) => {{
      e.preventDefault();
      const cat = item.getAttribute('data-category');
      filterByCategory(cat);
    }});
  }});
}}

function filterByCategory(cat) {{
  currentCategory = cat;
  if (cat === 'all') {{
    showAllTours = true;
  }}

  // Update Category Bar active classes
  const items = document.querySelectorAll('.category-item');
  items.forEach(item => {{
    const itemCat = item.getAttribute('data-category');
    if (itemCat === cat) {{
      item.classList.add('active');
    }} else {{
      item.classList.remove('active');
    }}
  }});

  // Smooth fade-in re-render of tours
  const grid = document.getElementById('tour-grid-container');
  if (grid) {{
    grid.style.opacity = '0';
    grid.style.transform = 'translateY(8px)';
    grid.style.transition = 'all 0.3s cubic-bezier(0.16, 1, 0.3, 1)';
    setTimeout(() => {{
      renderTours(cat);
      grid.style.opacity = '1';
      grid.style.transform = 'translateY(0)';
    }}, 180);
  }}

  // Update Title text
  const titleEl = document.getElementById('section-tour-title');
  if (titleEl) {{
    const titles = {{
      all: 'Tất Cả Tour Chinh Phục',
      trekking: 'Tour Trekking Chinh Phục',
      spiritual: 'Tour Hành Hương Tâm Linh',
      experience: 'Tour Trải Nghiệm & Thiên Nhiên',
      charity: 'Tour Thiện Nguyện Ý Nghĩa',
      near_hanoi: 'Tour Gần Hà Nội Trong Ngày'
    }};
    titleEl.textContent = titles[cat] || 'Danh Sách Tour';
  }}
}}
window.filterByCategory = filterByCategory;

function handleTourFilterChange() {{
  const searchInput = document.getElementById('tour-search-input');
  const clearBtn = document.getElementById('tour-search-clear');
  const diffSelect = document.getElementById('filter-difficulty');
  const durSelect = document.getElementById('filter-duration');
  const sortSelect = document.getElementById('filter-sort');

  searchKeyword = searchInput ? searchInput.value.trim().toLowerCase() : '';
  currentDifficulty = diffSelect ? diffSelect.value : 'all';
  currentDuration = durSelect ? durSelect.value : 'all';
  currentSort = sortSelect ? sortSelect.value : 'popular';

  if (clearBtn) {{
    if (searchKeyword) {{
      clearBtn.classList.remove('hidden');
    }} else {{
      clearBtn.classList.add('hidden');
    }}
  }}

  renderTours();
}}
window.handleTourFilterChange = handleTourFilterChange;

function clearTourSearch() {{
  const searchInput = document.getElementById('tour-search-input');
  if (searchInput) {{
    searchInput.value = '';
  }}
  handleTourFilterChange();
}}
window.clearTourSearch = clearTourSearch;

function resetTourFilters() {{
  const searchInput = document.getElementById('tour-search-input');
  const diffSelect = document.getElementById('filter-difficulty');
  const durSelect = document.getElementById('filter-duration');
  const sortSelect = document.getElementById('filter-sort');

  if (searchInput) searchInput.value = '';
  if (diffSelect) diffSelect.value = 'all';
  if (durSelect) durSelect.value = 'all';
  if (sortSelect) sortSelect.value = 'popular';

  searchKeyword = '';
  currentDifficulty = 'all';
  currentDuration = 'all';
  currentSort = 'popular';
  showAllTours = false;

  const titleEl = document.getElementById('section-tour-title');
  if (titleEl) titleEl.textContent = 'Tour Nổi Bật';

  filterByCategory('all');
}}
window.resetTourFilters = resetTourFilters;

// ==========================================
// 10. TOUR PAGES: every tour has its own page (tours/<slug>.html, built by build_tour_pages.py)
// ==========================================
function tourPageUrl(tourId, hash = '') {{
  const tour = TOURS_DATA.find(t => t.id === tourId);
  return tour ? `tours/${{tour.slug}}.html${{hash}}` : '#tours-section';
}}

function openTourDetailModal(tourId, initialTab = 1) {{
  location.href = tourPageUrl(tourId, initialTab === 2 ? '#about' : '');
}}

function openSmartBookingModal(tourId) {{
  location.href = tourPageUrl(tourId, '#booking');
}}

// ==========================================
// 12. WISHLIST & DRAWER SYSTEM
// ==========================================
function toggleWishlist(tourId, event) {{
  if (event) event.stopPropagation();

  if (wishlist.has(tourId)) {{
    wishlist.delete(tourId);
    showToast('Đã xóa khỏi danh sách', 'Đã bỏ lưu hành trình này.', 'info');
  }} else {{
    wishlist.add(tourId);
    showToast('Đã lưu yêu thích ❤️', 'Hành trình đã được thêm vào danh sách lưu!', 'success');
  }}

  try {{
    localStorage.setItem('dicunggio_wishlist', JSON.stringify([...wishlist]));
  }} catch (e) {{}}

  updateWishlistBadges();
  renderTours();
  if (!document.getElementById('wishlist-drawer')?.classList.contains('translate-x-full')) openWishlistDrawer();
}}

function updateWishlistBadges() {{
  const badgeCountEls = document.querySelectorAll('.wishlist-counter-badge');
  const count = wishlist.size;

  badgeCountEls.forEach(el => {{
    el.textContent = count;
    if (count > 0) {{
      el.classList.remove('hidden');
    }} else {{
      el.classList.add('hidden');
    }}
  }});
}}

window.openWishlistDrawer = function() {{
  const drawer = document.getElementById('wishlist-drawer');
  const list = document.getElementById('wishlist-items-container');
  if (!drawer || !list) return;

  const likedTours = TOURS_DATA.filter(t => wishlist.has(t.id));

  if (likedTours.length === 0) {{
    list.innerHTML = `
      <div class="py-12 text-center text-gray-400 space-y-3">
        <i data-lucide="heart-off" class="w-12 h-12 mx-auto stroke-1"></i>
        <p class="text-xs">Bạn chưa lưu tour nào vào danh sách yêu thích.</p>
        <button onclick="closeWishlistDrawer()" class="px-4 py-2 rounded-full bg-forest text-white text-xs font-bold hover:bg-forest/90">
          Khám phá tour ngay
        </button>
      </div>
    `;
  }} else {{
    list.innerHTML = likedTours.map(t => `
      <div class="flex items-center gap-3 p-3 bg-gray-50 rounded-2xl border border-gray-100 relative group">
        <img src="${{t.image}}" alt="${{t.title}}" class="w-16 h-16 rounded-xl object-cover shrink-0" />
        <div class="flex-1 min-w-0">
          <h5 class="font-bold text-xs text-gray-900 truncate">${{t.title}}</h5>
          <span class="text-[10px] text-gray-500 block">${{t.location}} • ${{t.duration}}</span>
          <span class="text-xs font-black text-forest mt-0.5 block">${{t.price}}</span>
        </div>
        <div class="flex flex-col gap-1 shrink-0">
          <button 
            type="button" 
            onclick="openTourDetailModal(${{t.id}}); closeWishlistDrawer();" 
            class="p-1.5 rounded-lg bg-white border border-gray-200 text-forest hover:bg-forest hover:text-white transition-colors"
            title="Xem chi tiết"
          >
            <i data-lucide="eye" class="w-3.5 h-3.5"></i>
          </button>
          <button 
            type="button" 
            onclick="toggleWishlist(${{t.id}})" 
            class="p-1.5 rounded-lg bg-white border border-gray-200 text-red-500 hover:bg-red-50 transition-colors"
            title="Bỏ thích"
          >
            <i data-lucide="trash-2" class="w-3.5 h-3.5"></i>
          </button>
        </div>
      </div>
    `).join('');
  }}

  drawer.classList.remove('translate-x-full');
  document.getElementById('drawer-overlay')?.classList.remove('hidden');
  initLucideIcons();
}};

window.closeWishlistDrawer = function() {{
  document.getElementById('wishlist-drawer')?.classList.add('translate-x-full');
  document.getElementById('drawer-overlay')?.classList.add('hidden');
}};

// ==========================================
// 13. SEARCH OVERLAY & REAL-TIME FILTER
// ==========================================
window.openSearchModal = function() {{
  const modal = document.getElementById('search-modal');
  const input = document.getElementById('search-modal-input');
  if (modal) {{
    modal.classList.remove('hidden');
    if (input) {{
      input.focus();
      input.value = '';
      renderSearchResults('');
    }}
  }}
}};

window.closeSearchModal = function() {{
  const modal = document.getElementById('search-modal');
  if (modal) modal.classList.add('hidden');
}};

window.handleLiveSearch = function(query) {{
  renderSearchResults(query.trim());
}};

// Lowercase and strip Vietnamese accents so "ta xua" finds "Tà Xùa".
function foldText(s) {{
  return String(s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/gi, 'd').toLowerCase();
}}

function escapeHtml(s) {{
  return String(s).replace(/[&<>"']/g, c => ({{ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }})[c]);
}}

function renderSearchResults(q) {{
  const container = document.getElementById('search-results-container');
  if (!container) return;

  if (!q) {{
    container.innerHTML = `
      <div class="py-6 text-center text-xs text-gray-400">
        Nhập tên ngọn núi hoặc địa danh (vd: Yên Tử, Tà Xùa, Kỳ Quan San, Cúc Phương...)
      </div>
    `;
    return;
  }}

  const fq = foldText(q);
  const results = TOURS_DATA.filter(t => foldText([t.title, t.location, t.description, t.code].join(' ')).includes(fq));

  if (results.length === 0) {{
    container.innerHTML = `
      <div class="py-8 text-center text-xs text-gray-500">
        Không tìm thấy hành trình nào với từ khóa "<strong>${{escapeHtml(q)}}</strong>".
      </div>
    `;
  }} else {{
    container.innerHTML = results.map(t => `
      <a 
        href="tours/${{t.slug}}.html"
        class="flex items-center gap-3 p-2.5 rounded-xl hover:bg-emerald-50/70 transition-colors cursor-pointer border-b border-gray-100 last:border-0"
      >
        <img src="${{t.image}}" alt="${{t.title}}" class="w-12 h-12 rounded-lg object-cover shrink-0" />
        <div class="flex-1 min-w-0">
          <div class="flex items-center gap-1.5">
            <span class="text-[9px] font-extrabold px-1.5 py-0.2 rounded bg-emerald-100 text-forest">${{t.code}}</span>
            <h5 class="font-bold text-xs text-gray-900 truncate">${{t.title}}</h5>
          </div>
          <span class="text-[11px] text-gray-500 truncate block mt-0.5">${{t.location}} • ${{t.duration}}</span>
        </div>
        <span class="text-xs font-black text-forest shrink-0">${{t.price}}</span>
      </a>
    `).join('');
  }}
}}

// ==========================================
// 15. REVIEWS & TESTIMONIALS MODAL
// ==========================================
window.openReviewsModal = function() {{
  const modal = document.getElementById('reviews-modal');
  const container = document.getElementById('reviews-list-container');
  if (!modal || !container) return;

  container.innerHTML = TESTIMONIALS_DATA.map(rev => `
    <div class="p-4 bg-gray-50/80 rounded-2xl border border-gray-100 space-y-2">
      <div class="flex items-center justify-between">
        <div class="flex items-center gap-2.5">
          <img src="${{rev.avatar}}" alt="${{rev.name}}" class="w-9 h-9 rounded-full object-cover border border-emerald-100 shadow-2xs" />
          <div>
            <h5 class="font-bold text-xs text-gray-900 leading-tight">${{rev.name}}</h5>
            <span class="text-[10px] text-forest font-medium flex items-center gap-1.5 flex-wrap">
              <span>${{rev.role}}</span>
              <span class="inline-flex items-center gap-0.5 text-[9.5px] font-bold text-emerald-700 bg-emerald-50 px-1.5 py-0.2 rounded-full border border-emerald-200">
                <i data-lucide="badge-check" class="w-3 h-3 text-emerald-600"></i>
                <span>✓ Đã hoàn thành chặng</span>
              </span>
            </span>
          </div>
        </div>
        <div class="flex text-amber-400">
          ${{Array(rev.rating).fill('<i data-lucide="star" class="w-3 h-3 fill-amber-400 text-amber-400"></i>').join('')}}
        </div>
      </div>
      <p class="text-xs text-gray-700 italic leading-relaxed">${{rev.comment}}</p>
      <span class="text-[10px] text-gray-400 block text-right">${{rev.date}}</span>
    </div>
  `).join('');

  modal.classList.remove('hidden');
  document.body.style.overflow = 'hidden';
  initLucideIcons();
}};

window.closeReviewsModal = function() {{
  const modal = document.getElementById('reviews-modal');
  if (modal) {{
    modal.classList.add('hidden');
    document.body.style.overflow = '';
  }}
}};

// ==========================================
// 16. TOAST NOTIFICATION UTILITY
// ==========================================
function showToast(title, message, type = 'info') {{
  const toast = document.createElement('div');
  toast.className = `fixed bottom-5 right-5 z-50 max-w-sm w-full p-4 rounded-2xl bg-white shadow-2xl border border-gray-100 flex items-start gap-3 transform translate-y-10 opacity-0 transition-all duration-300 pointer-events-auto`;

  let iconHtml = '<i data-lucide="info" class="w-5 h-5 text-forest shrink-0 mt-0.5"></i>';
  if (type === 'success') {{
    iconHtml = '<i data-lucide="check-circle-2" class="w-5 h-5 text-emerald-600 shrink-0 mt-0.5"></i>';
  }} else if (type === 'error') {{
    iconHtml = '<i data-lucide="alert-circle" class="w-5 h-5 text-red-500 shrink-0 mt-0.5"></i>';
  }}

  toast.innerHTML = `
    ${{iconHtml}}
    <div class="flex-1 min-w-0">
      <h6 class="font-bold text-xs text-gray-900">${{title}}</h6>
      <p class="text-xs text-gray-500 mt-0.5">${{message}}</p>
    </div>
    <button onclick="this.parentElement.remove()" class="text-gray-400 hover:text-gray-600 p-1">
      <i data-lucide="x" class="w-4 h-4"></i>
    </button>
  `;

  document.body.appendChild(toast);
  initLucideIcons();

  setTimeout(() => {{
    toast.classList.remove('translate-y-10', 'opacity-0');
  }}, 50);

  setTimeout(() => {{
    toast.classList.add('translate-y-10', 'opacity-0');
    setTimeout(() => toast.remove(), 300);
  }}, 3500);
}}

// ==========================================
// 17. SCROLL OBSERVERS & INTERACTIONS
// ==========================================
function setupScrollReveal() {{
  const elements = document.querySelectorAll('.reveal-on-scroll');
  if (!elements.length) return;

  const reveal = (el) => {{
    if (!el) return;
    el.classList.add('revealed');
    el.classList.add('visible');
  }};

  if (!('IntersectionObserver' in window)) {{
    elements.forEach(reveal);
    return;
  }}

  const observer = new IntersectionObserver((entries) => {{
    entries.forEach(entry => {{
      if (entry.isIntersecting) {{
        reveal(entry.target);
        observer.unobserve(entry.target);
      }}
    }});
  }}, {{ threshold: 0.05, rootMargin: '0px 0px 100px 0px' }});

  elements.forEach(el => {{
    const rect = el.getBoundingClientRect();
    const hash = window.location.hash ? window.location.hash.substring(1) : '';
    if (rect.top < window.innerHeight + 150 || (hash && el.id === hash)) {{
      reveal(el);
    }} else {{
      observer.observe(el);
    }}
  }});

  // Guarantee reveal after 500ms
  setTimeout(() => {{
    elements.forEach(reveal);
  }}, 500);

  // Hash navigation listener
  window.addEventListener('hashchange', () => {{
    const activeHash = window.location.hash ? window.location.hash.substring(1) : '';
    if (activeHash) {{
      const target = document.getElementById(activeHash);
      if (target) reveal(target);
    }}
  }});
}}

function setupScrollSpy() {{
  const sections = document.querySelectorAll('section[id], main[id]');
  const navLinks = document.querySelectorAll('.nav-link');

  window.addEventListener('scroll', () => {{
    let current = '';
    const scrollPos = window.scrollY + 200;

    sections.forEach(section => {{
      const sectionTop = section.offsetTop;
      const sectionHeight = section.offsetHeight;
      if (scrollPos >= sectionTop && scrollPos < sectionTop + sectionHeight) {{
        current = section.getAttribute('id');
      }}
    }});

    navLinks.forEach(link => {{
      const href = link.getAttribute('href');
      if (href && href.startsWith('#')) {{
        const targetId = href.substring(1);
        if (targetId === current) {{
          link.classList.add('active');
        }} else {{
          link.classList.remove('active');
        }}
      }}
    }});
  }});
}}

// ==========================================
// 18. POLICY MODAL CONTROLLER
// ==========================================
window.openPolicyModal = function() {{
  const modal = document.getElementById('policy-modal');
  if (modal) {{
    modal.classList.remove('hidden');
    document.body.style.overflow = 'hidden';
    initLucideIcons();
  }}
}};

window.closePolicyModal = function() {{
  const modal = document.getElementById('policy-modal');
  if (modal) {{
    modal.classList.add('hidden');
    document.body.style.overflow = '';
  }}
}};
"""

with open('assets/js/main.js', 'w', encoding='utf-8') as f:
    f.write(js_content)

print("assets/js/main.js generated successfully!")
