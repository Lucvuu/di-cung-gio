# Design System — Trekking Đi Cùng Gió

## Visual Direction

**Editorial Outdoor & Trailhead Ledger** — full-bleed Vietnamese highland photography paired with crisp modern neo-grotesk editorial typography, hairline dividers, generous whitespace, and deep midnight-pine chapters. Zero decorative handwriting fonts, zero boxed portal clutter, mobile-first ergonomics across all 21 pages (`index.html` + 20 `tours/*.html`).

## Color Architecture

| Role | Token | Hex | Usage |
|---|---|---|---|
| Paper Ground | `--bg-paper` / `bg-paper` | `#F4F7F5` | Primary page canvas (cool mountain mist) |
| Surface | `--bg-surface` / `bg-white` | `#FFFFFF` | Expedition cards, modals, filter controls |
| Dark Chapter Ground | `--bg-pine` / `bg-pine` | `#102820` | Hero backdrop, Trailhead Departure Ledger, Tour Booking header |
| Deep Footer Ground | `--bg-pine-deep` / `bg-pine-deep` | `#0A1B15` | Footer canvas |
| Primary Brand Anchor | `--color-forest` / `bg-forest` | `#1E4D3B` | Primary CTAs, active tabs/pills, prices, icons |
| Primary Hover | `--color-forest-dark` | `#15382B` | Primary button hover states |
| Soft Forest Tint | `--color-forest-soft` / `bg-mint-soft` | `#E7F2EC` | Subtle summary panels, policy highlights, active waypoint rows |
| Summit Accent | `--color-gold` / `amber-400` | `#F59E0B` | Summit pins, dark-surface dates & primary dark highlights |
| Primary Ink | `--ink-primary` / `text-ink` | `#141B18` | Headings & primary body copy (≥ 14:1 on alabaster/white) |
| Secondary Ink | `--ink-secondary` / `text-ink-secondary` | `#48534E` | Metadata, descriptions, secondary labels (≥ 7.1:1 on white/alabaster) |
| Hairline Border | `--line-hairline` / `border-hairline` | `#DDE5E0` | Editorial dividers, card edges, form borders |

## Typography

- **Display (`font-display`):** `Bricolage Grotesque` (600, 700, 800) with tight `-0.025em` tracking and `text-wrap: balance`.
- **Body (`font-sans`):** `Be Vietnam Pro` (400, 500, 600, 700, 800) with `text-wrap: pretty` and comfortable `max-w-[60ch]` reading measure.
- **Technical Data (`font-mono-tech`):** `JetBrains Mono` (500, 600, 700) with `tabular-nums`, reserved strictly for altitudes (`2.868m`), distances (`12 km`), tour codes (`PSP01`), prices, and departure dates (`26/12`).

## Core Components & Layout Rhythm

1. **Adaptive Sticky Header:** Transparent glass over the dark hero, transitioning smoothly to solid cool mountain mist (`.scrolled`) on scroll; 4 top-level nav links + Search (`/`) + Saved drawer + Register CTA.
2. **Full-Bleed Hero + Inline Finder:** High-resolution landscape photography (`hero-bg.jpg`, `tour-yen-tu.jpg`, `tour-ta-chi-nhu.jpg`) with lower-third editorial H1, working inline search/difficulty/duration finder bar, and quiet progress segments (`01 / 03`).
3. **Expedition Cards (`grid-cols-1 sm:grid-cols-2 lg:grid-cols-3`):** Clean `4:3` image with max 2 top corners used (`code · altitude` pill + 40px heart button), mono technical line, bold display title, 2-line summary, and hairline footer with price + next dynamic departure date + `Chi tiết →`.
4. **Trailhead Departure Ledger (`bg-pine`):** Full-width dark pine departure board with filter tabs (`Chuyến tiêu biểu` / `Leo núi 2–3 ngày` / `Đi trong ngày`), mono dates, Vietnamese weekdays, difficulty bars, and direct `?date=YYYY-MM-DD#booking` links.
5. **Unified Action Dock:** Single right-aligned floating Zalo + Hotline pill with `#back-to-top` cleanly stacked directly above it (no left/right floating collision).
6. **Tour Detail Pages (`tours/*.html`):** Shared header/hero/typography system, 2-way interactive elevation profile ↔ waypoint list, Prev/Next keyboard lightbox, `?date=` prefill, pax stepper, synced wishlist/share header buttons, and mobile sticky booking bar.

## Motion & Accessibility

- Single exponential ease-out (`cubic-bezier(0.16, 1, 0.3, 1)`), subtle `1.045` image zoom on hover, zero distracting bounce/pulse clutter.
- Full `@media (prefers-reduced-motion: reduce)` support, WCAG AA contrast ≥ 4.5:1 across light and dark grounds, brand `:focus-visible` rings, `Esc` modal dismissal, and ≥ 40–44px mobile touch targets.
