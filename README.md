# Creators' Studio by Ramanaidu — Primer-style redesign

A revamp of the Creator School site (Ramanaidu Studios, Hyderabad) in the visual language of primer.com:
white paper, 1px black rules, graph-paper grids, and yellow / blue / orange / green colour blocks.

- **Type:** Federo (display, tightened with negative tracking and a light stroke) + Inter Tight (text), both Google Fonts.
- **Palette:** `#FED933` yellow, `#377EF0` blue, `#FE6D2E` orange, `#00AD6F` green, black ink on white.
- **Pages:** `/`, `/why-us`, `/why-create`, `/syllabus`, `/creators`, `/mentors`, `/admissions`, `/apply`, `/faqs`, `/privacy`, `/terms` (clean URLs on Vercel).
- **Content & images:** carried over from the previous site (`vamshicreates/creator-school-ramanaidu-studios`). Images are responsive WebP at 640 / 1280 / 1920 px.

## Edit

Pages are generated from `src/build.py` (content lives there and in `src/creators.json`; privacy policy and terms copy in `src/legal.py`):

```sh
python3 src/build.py
```

Styles: `assets/css/style.css`. Behaviour (menu, reveals, carousel, rails, tabs): `assets/js/main.js`.

Static site, no build step on Vercel (framework preset: Other, output directory `.`).
