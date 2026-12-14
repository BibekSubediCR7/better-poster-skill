# The #betterposter method: background and details

This file summarizes, in our own words, what Mike Morrison has said publicly about research posters. For his own explanations, watch his videos and read his templates (links in `sources.md`). Nothing here is written or endorsed by him.

## Who he is

Mike Morrison is an organizational psychologist who worked in UX design before his PhD at Michigan State University. In March 2019, as a graduate student, he released an animated video, *How to create a better research poster in less time*, with free PowerPoint templates on the Open Science Framework. It went viral under the hashtag #betterposter, passed a million views, and was covered by NPR, Inside Higher Ed and others. In July 2020 he released a second video ("Generation 2") with new layouts and the principles behind them. He later worked as a UX researcher at Curvenote, on better ways to publish science.

## The problem he describes

- **Too much text, too little time.** Traditional posters put the whole paper on a wall. Reading one takes around ten minutes, and a poster session has hundreds.
- **Hidden results.** The finding sits in a small "Results" box, after the Introduction and Methods, in the same small font.
- **Looks rigorous, isn't read.** Dense posters feel credible because they look like effort. Morrison links this to the affect heuristic. Most of the text goes unread.
- **Lost value for science.** Poster sessions are where many researchers share new work. If little is learned per poster, the whole system wastes time.

## His solution, version 1 (2019)

A "hard reset" layout with three zones:

1. **Main finding** in the center: one plain-language sentence in very large type on a solid color, key words in bold. It takes the place of the academic title as the dominant element.
2. **Silent Presenter** sidebar on the left: title, authors, and brief Introduction, Methods, Results and Discussion as short bullets, for people who want more without talking to the presenter.
3. **Ammo bar** on the right: extra figures, tables and details for the presenter to use in conversation.

Plus a **QR code** to the full paper, so depth is one scan away instead of printed on the wall.

Early updates to the template (2019) included a smaller QR code (about 5 inches, scannable from about 4 feet), a more skimmable Silent Presenter sidebar, a portrait draft, and community LaTeX versions (portrait and landscape).

## Generation 2 (July 2020)

Morrison's response to feedback from the first year:

- **Bigger figures and more data.** The most common fair complaint about version 1 was that figures were too small. Generation 2 adds layouts with a large central figure under the finding.
- **Three new layouts**, adding up to a family of recommended designs, including landscape and portrait options.
- **Principles, not just templates**, so people can design their own:
  1. Need to know before nice to know (the inverted pyramid).
  2. Lower cognitive load.
  3. Lower interaction cost.
  4. Plain language over jargon.
- He has said that first reactions were roughly 70% positive, and that after the changes about 90% of people liked the newer designs.

## The official site and template kit today

Morrison's ScienceUX group hosts the method at https://betterposter.scienceux.org/. Its "latest templates" kit (generated 2026-09-01) contains four templates, all dedicated to the public domain under CC0 1.0:

- **Classic Portrait** (`classic-v1-en.pptx`, A0), by Mike Morrison.
- **Classic Landscape** (`classic-landscape-v1-en.pptx`, 54 × 36 in), by Mike Morrison. This is a 32-slide pack: the Presenter, Figure Hero, Data Art and Original layouts; tips (add a key figure, on-theme backgrounds, "hat" icons, left-align long punchlines); a gallery of real posters; community mods (R Markdown, LaTeX, #butterposter, the "L" layout, a middle-ground poster by Andrew R. Smith); translations; QR code help; the research behind the design; a layout FAQ; and his design philosophy.
- **Doctors Without Borders Portrait** (`doctors-without-borders-portrait-v2-en.pptx`, A0), by Mike Morrison, Rieke Schäfer and Michael Lai, with a filled-in example.
- **Presenter Layout** (`presenter-v1-en.svg`, vector), by Mike Morrison.

The kit also has an accessibility checklist: takeaway headline at least 72 pt; body text 24–28 pt sans-serif; lines under 65 characters; contrast at least 4.5:1; never color alone; colorblind-safe palettes; QR code at least 2.5 × 2.5 in at eye level, linking to an accessible HTML summary, the PDF and high-resolution SVG figures. Print at 300 DPI. See `layouts.md` for each layout's measured structure.

## Virtual posters

For online sessions he advised clickable links instead of QR codes, since scanning adds friction on a screen, and suggested that virtual posters deserve their own formats, such as scrolling or swipe-through designs. He also experimented with augmented reality, for example pointing a phone at a poster to see a 3D model.

## Evidence so far

- **Morrison's preliminary data (around 2020):** eye tracking favored version 1 over a traditional layout; presenters and attendees preferred it at three of four conferences; it drew more visitors at some. He described this as preliminary.
- **Field study at two conferences (ScienceUX):** presenters found billboard posters faster to prepare and more interactive, and most planned to reuse the format. Attendees preferred them for understanding the main message and for looks, but preferred traditional posters for methods and rigor. The authors recommended showing methods and rigor more clearly.
- **Exit survey reported by Inside Higher Ed:** at one conference where every poster used the format, 68% of attendees preferred even a plain #betterposter layout to a traditional one.

## Main criticisms

- Methods, data and rigor get squeezed or left out.
- Complex visual results (microscopy, maps) don't fit narrow sidebars.
- A sentence title can feel like advertising.
- The center can waste space if it holds only text on color.
- Some fields and conferences expect the traditional format, and a very different poster can confuse or look less serious.

Morrison accepted some of these (and changed the design in Generation 2) and argued that others reflect habit more than evidence, since the traditional poster itself was never tested.

## Community adaptations

- **APA template** (2019), with "Wonkville" in place of "Ammo bar".
- **Cochrane colloquium templates**, made with Morrison.
- **LaTeX classes**: landscape `betterposter` (Rafael Bailo, Lana Sinapayen) and a portrait version (Daniel Bradford).
- **MIT CommLab's "#evenbetterposter"**: keeps the sentence title and adds more data panels.
- **"Butter poster"** and other playful spin-offs.
