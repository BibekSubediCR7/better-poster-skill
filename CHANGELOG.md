# Changelog

## 1.3.1 (31 December 2026)
- **Figures.** The skill uses figures from your paper when they read well on a poster, and redraws or makes clearer ones from the paper's exact numbers when they don't. It never estimates values from a picture, and says where each figure came from.
- **Fixed:** the skill's description was cut off at "#betterposter", so AI tools saw only half of it and could miss when to use the skill.
- Step-by-step instructions in the README and on the website, and a direct download link.

## 1.3.0 (22 December 2026)
Suggested by Mike Morrison after he tested the skill.
- **Visual picker.** See your own finding on every layout and in every look before anything is built (`assets/picker.html`, and `choose.html` on the website).
- **Your own colors and fonts.** Change them in the picker with a live preview and a contrast warning, or just say what you want, including a color for one thing in a figure.
- **Layout choice.** The skill now suggests a layout from the content instead of defaulting to the original. The questions table in SKILL.md was broken, so some questions could be missed; fixed.
- **New layout:** Presenter from Morrison's template pack. The earlier Presenter is now "Presenter, four figures" (`template-presenter-4up.html`).
- **Eight looks** that match colors and fonts to the feeling of the finding, with the evidence and its limits in `references/looks.md`.
- Templates can be recolored with a few CSS variables. Large figures no longer push the layout past the page edge. The QR code no longer overlaps figure 4, and three colors were darkened for contrast.

## Release v1.2.0 (16 December 2026)
- Published as a GitHub release with `better-poster.zip` attached. Download it from the Releases page.

## Website (December 2026)
- Added a GitHub Pages site (`index.html`, `viewer.html`, `layouts.js`, `docs/previews/`): every layout can be viewed live, scaled to fit a laptop or phone, filtered by landscape, portrait or screen, opened at full size or saved as a PDF.

## 1.2.0 (December 2026)
- Layouts rebuilt from Mike Morrison's real template files (official kit from betterposter.scienceux.org), measuring zones, sizes, fonts and colors.
- Seven layouts: Classic Landscape, Classic Portrait, Portrait v2 (Doctors Without Borders), Presenter, Figure Hero, Data Art, plus Screen 16:9. Removed the guessed "Hero figure" and "Multiple findings" templates.
- Added `official-templates/` with Morrison's original files (CC0), unchanged, with credit.
- New guidance from his files: figure takeaways above every figure, anti-takeaway limitations, no color in sidebars, bold presenter first names, left-align long takeaways, QR at least 2.5 in, 28 pt minimum body text, 300 DPI, his layout FAQ and design notes.

## 1.1.0 (December 2026)
- The skill now asks up to five optional questions before building (layout, size, audience, output, colors), shows the layout picture, and uses stated defaults for anything skipped.
- Six layouts: Classic Landscape, Classic Portrait and Presenter (based on the official layouts at betterposter.scienceux.org), plus Hero figure, Multiple findings and Screen 16:9.
- New `references/layouts.md` with sizes, wireframes and when to use each.
- Five new print templates that save to PDF at true size; the old landscape template is now `template-screen-16x9.html`.
- Accessibility guidance from ScienceUX (72 pt takeaway, 4.5:1 contrast, accessible QR targets).
- Credits and sources now point to Morrison's official site; his templates are CC0.

## 1.0.0 (December 2026)
- First public release.
- Morrison's three zones (Main finding, Silent Presenter, Ammo bar), QR code guidance, Generation 2 layouts and principles.
- Main-finding writing rules with before/after examples.
- Humanizer step for all poster text.
- Design rules against the "made by AI" look.
- 16-point audit checklist.
- Virtual-poster guidance.
- Section on common criticisms and how to answer them.
- Starter HTML template (1920×1080).
