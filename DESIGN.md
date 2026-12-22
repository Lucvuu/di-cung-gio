# DESIGN.md — Trekking Đi Cùng Gió

## Visual Architecture

Editorial outdoor publication and trailhead ledger across the homepage (`index.html`) and all 20 route pages (`tours/*.html`). Content hierarchy comes from photography, typography, whitespace, and 1px hairline rules (`#D8E1DC`) — never nested boxes, pastel alert cards, frosted-glass overlays, or decorative pill badges.

## Palette & Surfaces

- **Light Ground (`--bg-paper`):** `#F4F7F5` (cool mountain mist)
- **Elevated Sheet (`--bg-surface`):** `#FFFFFF` (modals, drawers, booking panel, elevation chart sheet)
- **Dark Chapters (`--bg-pine` / `--bg-pine-deep`):** `#102820` / `#0A1B15` (hero scrims, departure ledger, footer)
- **Brand Anchor (`--color-forest` / `--color-forest-dark`):** `#1E4D3B` / `#15382B`
- **Accent (`--color-gold`):** `#F59E0B` (restrained highlight on dark surfaces and summit markers)
- **Inks (`--ink-primary` / `--ink-secondary`):** `#141B18` / `#48534E` (placeholders `#5C6862`, ≥4.5:1 on white/mist)
- **Hairline Divider (`--line-hairline`):** `#D8E1DC`

## Typography

- **Display:** `Bricolage Grotesque` (weights 600–800, `-0.025em` tracking, `text-wrap: balance`)
- **Body & Tabular Data:** `Be Vietnam Pro` (weights 400–800) with `font-variant-numeric: tabular-nums` for prices, altitudes, distances, dates, and phone numbers. No monospace costume on Vietnamese prose.

## Structural & Anti-Slop Rules

1. **Zero nested cards & zero pastel traffic-light boxes:** Modals (including `#policy-modal` and `#quick-booking-modal`) and drawers use a single white architectural sheet (`rounded-xl`, `border border-hairline`) subdivided strictly by 1px hairline rules, typographic weight, and spacing.
2. **Borderless editorial tour grids:** Tour listings on the homepage and related-tours strip place crisp 4:3 photography (`rounded-lg`, unobstructed) directly on the ground with typography and a bottom hairline underneath.
3. **Architectural geometry:** `rounded-xl` for modals/panels, `rounded-lg` for photos and primary buttons, `rounded-md` for compact filters and date chips. `rounded-full` is reserved strictly for circular elements (avatars, circular icon buttons, elevation pins).
4. **No decorative AI tropes:** No `sparkles` icons, no fake `01/02/03` numbering on non-sequential lists, no frosted-glass hero stat boxes, no pill kickers above headings.
5. **Honest conversion flow:** All departure dates are computed dynamically via `assets/js/departures.js`, and all booking forms hand off transparently to Zalo / Hotline `0965 983 302`.
