# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Young Vietnamese trekkers, office workers, and weekend outdoor enthusiasts departing from Hanoi (solo travelers, friend groups, and first-time mountain hikers) browsing mostly on smartphones during commutes/evenings and comparing routes on desktop before booking via Zalo or phone.

## Product Purpose

Help visitors discover, compare, and request booking for 20 real guided trekking, spiritual mountain, cultural experience, and highland charity trips across Northern Vietnam with transparent pricing, real schedules, clear difficulty ratings, and honest cancellation policies. Success is a visitor effortlessly finding the right mountain route for their fitness level and schedule, trusting the team's professionalism, and initiating a Zalo or phone booking with pre-filled details.

## Positioning

Authentic Northern Vietnam guided trekking departing from Hanoi with guaranteed departures from just 5 guests, honest official itineraries (no fabricated seat scarcity or fake backend confirmation codes), dynamically calculated upcoming departure dates, wooden eco-medals, and dedicated route elevation profiles for every single mountain.

## Operating Context

- Zero-build static website hosted on GitHub Pages (`https://lucvuu.github.io/di-cung-gio/`).
- No backend server: all booking/consultation requests copy structured trip details and hand off cleanly to Zalo (`0965 983 302`) or phone call (`tel:0965983302`).
- Single source of truth for all 20 tours: `scripts/parsed_tours.json`, which generates `assets/js/main.js` (via `scripts/generate_main_js.py`) and all 20 SEO tour pages `tours/<slug>.html` + `sitemap.xml` (via `scripts/build_tour_pages.py`).
- Fixed Hanoi pickup points: `55 Nguyễn Quốc Trị` and `489 Hoàng Quốc Việt`, Cầu Giấy, Hà Nội. Office: `126 Trần Tử Bình, Cầu Giấy, Hà Nội`.

## Capabilities and Constraints

- Preserve 100% factual tour data (20 official tours, real prices, official itineraries, included/excluded services, real altitudes, real trail waypoints, dynamic departure dates via `assets/js/departures.js`, and official cancellation/reschedule policy: 100% refund >10 days, 45-day credit 5–10 days, non-refundable <5 days).
- Zero-build architecture (HTML5, Tailwind CDN, vanilla ES6+, Lucide icons).
- Full redesign of both the Homepage (`index.html`) and all 20 Tour Detail Pages (`tours/*.html`) for cohesive desktop and mobile-first experience.

## Brand Commitments

- Brand name: **Trekking Đi Cùng Gió** — *"Khám phá thiên nhiên, chinh phục mọi giới hạn"*.
- Preserve deep forest green (`#1E4D3B`) as the anchor brand color.
- Retire the old Dancing Script handwriting font and legacy 72/28 boxed portal layout completely; move to a crisp modern outdoor/editorial aesthetic with generous whitespace, sharp high-resolution Vietnamese mountain photography, and mobile-first ergonomics.

## Evidence on Hand

- `scripts/parsed_tours.json`: 20 verified Northern Vietnam tours with itineraries, route steps, elevation trail points, histories, included/excluded lists, and packing checklists.
- `assets/images/`: Authentic local photography of Tà Xùa, Yên Tử – Chùa Đồng, Sa Mu – U Bò, Kỳ Quan San, Tà Chì Nhù, Fansipan, Lảo Thẩn, Lùng Cúng, Nhìu Cồ San, Ba Vì, Cúc Phương, Suối Cửa Tử, Đà Giang, etc. Note: `tour-ky-quan-san.jpg` (502×321) and `tour-phu-sa-phin.jpg` (525×417) are smaller resolution and must not be stretched full-bleed as 1920px hero banners; use high-res `hero-bg.jpg` (1920×1080), `tour-yen-tu.jpg` (1000×750), `tour-ta-xua.jpg` (1000×750), `tour-ta-chi-nhu.jpg` (1000×750), `tour-mu-cang-chai.jpg` (1000×750), `tour-ba-vi.jpg` (1000×667) for large hero/feature slots.
- Real testimonials from Nguyễn Thu Hà, Lê Minh Đức, and Trần Thị Mai (do not fabricate extra reviews or fake seat counts).

## Product Principles

- **Mobile-first expedition clarity:** Every screen must feel effortless with one thumb on a 390px phone and spacious, editorial, and authoritative on 1440px desktop.
- **Photography leads, chrome recedes:** Let Vietnam's cloud seas, ridge trails, and mountain shrines command attention; eliminate badge clutter, redundant borders, and boxed widgets.
- **Honest utility over gimmicks:** Real dynamic dates, clear difficulty & distance cues, scannable itineraries, and frictionless Zalo/phone handoff.
- **Unified system across all 21 pages:** Homepage and all 20 tour detail pages share one coherent typographic hierarchy, color architecture, spacing rhythm, and interaction grammar.

## Accessibility & Inclusion

- WCAG AA contrast (≥ 4.5:1 body text, ≥ 3:1 large text), ≥ 44px touch targets on mobile, full keyboard navigation (`Esc`, focus rings, semantic links/buttons), and `prefers-reduced-motion` support.
