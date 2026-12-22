# Choosing a layout

Mike Morrison's official #betterposter templates are free at **https://betterposter.scienceux.org/** and are dedicated to the public domain (**CC0 1.0**). The files themselves are in this repo's `official-templates/` folder. The descriptions below come from opening those files: sizes, zones, fonts and colors are measured from them.

Show the layouts with the user's own finding on them (`../assets/picker.html`, see Step 3 of SKILL.md) and suggest one from the "Use when" column. Don't default to the original out of habit.

| # | Layout | Shape and size | Use when | Official file | This skill's template |
|---|---|---|---|---|---|
| 1 | **Classic Landscape** (the original) | 54 × 36 in | The user wants the 2019 design, or no figure is strong enough to lead | `classic-landscape-v1-en.pptx`, slide 6 | `template-classic-landscape.html` |
| 2 | **Classic Portrait** | A0, 33.1 × 46.8 in | Tall boards; two main results | `classic-v1-en.pptx` | `template-classic-portrait.html` |
| 3 | **Portrait v2** (Doctors Without Borders) | A0, 33.1 × 46.8 in | Tall boards; photo-heavy or field work; most guidance built in | `doctors-without-borders-portrait-v2-en.pptx` (Morrison, Rieke Schäfer, Michael Lai) | `template-portrait-v2.html` |
| 4 | **Presenter** | 54 × 36 in | A finding, a method and one or two results to talk through | `classic-landscape-v1-en.pptx`, slide 3 | `template-presenter.html` |
| 4b | **Presenter, four figures** | Landscape, about 3:2, vector (any size) | You'll walk people through three or four results | `presenter-v1-en.svg` | `template-presenter-4up.html` |
| 5 | **Figure Hero** | 54 × 36 in | One figure carries the result | `classic-landscape-v1-en.pptx`, slide 4 | `template-figure-hero.html` |
| 6 | **Data Art** | 54 × 36 in | One striking visualization that needs almost no words | `classic-landscape-v1-en.pptx`, slide 5 | `template-data-art.html` |
| 7 | **Screen 16:9** (this skill) | 1920 × 1080 px | Virtual sessions, screen sharing, ePosters | (none) | `template-screen-16x9.html` |

The landscape `.pptx` is a 32-slide pack: the four layouts on slides 3–6 (it calls them Presenter, Figure Hero, Data Art and Original), then design tips, a gallery, community mods, translations, QR code help, the research behind the design, and a FAQ. The website also has a separate Presenter SVG with four figures; the skill includes both.

---

## 1. Classic Landscape (the original)
54 × 36 in. Fonts in the file: Lato. Colors: white sidebars, dark grey billboard `#262626`.
```
+------------+--------------------------------+----------+
| Title:     |                                | AMMO BAR |
| Subtitle   |  Main finding goes here,       | extra    |
| [PRESENTER |  translated into plain English.| graphs,  |
|  name]     |  Emphasize the important words.| tables,  |
| BACKGROUND |  (white, left-aligned, ~125 pt)| figures, |
| METHODS    |                                | nuance   |
| (numbered, |      [key figure / image]      | "keep it |
|  flowchart)|                                |  messy"  |
| RESULTS    | [QR] [phone] Take a picture to | authors  |
| 12.65 in   |      download the full paper   | [logo]   |
|            |          30.5 in               | 10.8 in  |
+------------+--------------------------------+----------+
```
From the file's speaker notes:
- Keep text inside the gutter guides (PowerPoint: View > Guides).
- Don't split an author's name across two lines. **Bold the first names** of anyone presenting in person.
- Background, methods and results: never below 28 pt; if there's spare space, make the text bigger until it fills.
- **No color in the sidebars except inside graphs and figures.** Color there pulls attention from the center.

## 2. Classic Portrait (A0)
33.1 × 46.8 in. Fonts in the file: Segoe UI (Inter is a close free match). Colors: `#262626` bands, `#F2F2F2` boxes.
```
+----------------------------------------+
| TAKEAWAY (not title), white on dark,   |  8.3 in band, ~113 pt bold
| "Teach people what you learned in 5 s" |
+----------------------------------------+
| Title goes here (italic, ~62 pt)       |
| [Background: 1-2 sentences] grey box   |
| Result 1: what the graph | Result 2: … |  42 pt takeaway lines
| [figure card]            | [figure]    |
| Methods  [Survey] [Longitudinal] tags  |
| [1 step diagram]  [2 step diagram]     |
| [Limitation: the anti-takeaway] grey   |
+----------------------------------------+
| [QR] Presenter First Last, authors [logo] |  dark footer band
+----------------------------------------+
```

## 3. Portrait v2 (Doctors Without Borders)
33.1 × 46.8 in. By Mike Morrison, Rieke Schäfer and Michael Lai. Fonts: Noto Sans (Atkinson Hyperlegible for the poster number). Colors: navy band `#010A1D`, grey boxes `#F1F1F1`, blue takeaway rules `#2366F9`, grey footer `#A1A6B1`. The file includes a filled-in real example (slide 2).
```
+----------------------------------------+
| Key takeaway as a short, plain  [#01]  |  navy band, poster number top right
| -language headline                     |
+----------------------------------------+
| Title (bold italic, 2nd most important)|
| Background: a couple of sentences      |  grey box
| | Figure takeaway  | | Figure takeaway |  blue left rule above each figure
| [most important    | [key image]       |
|  image, top-left]  |                   |
| caption            | caption           |
| Methods & Additional Results ------    |
| short intro on what's left for paper   |
| [photo] > [chart] > [table]            |  small figures with takeaways, arrows
| Limitations: anti-takeaway             |  grey box
+----------------------------------------+
| [QR] authors              [org logo]   |  grey footer
+----------------------------------------+
```
Guidance written into this file:
- The paper title is the **second** most important text; full titles are too long to grasp while browsing.
- Background: just the couple of sentences from your abstract that orient people, not the whole intro.
- People look **top-left first**, so the most important figure goes there.
- **Every figure needs a takeaway at the top**; a caption is optional. Write "Shows happiness going up", not "Happiness over time".
- Limitations: include an **anti-takeaway** that names the key threat to generalizability ("Sample size was pretty small and mostly horses").
- You can't add something without making something else smaller; leave nice-to-know detail for the paper and link to it with the QR code.

## 4. Presenter
54 × 36 in, slide 3 of the landscape pack. Colors in the file: dark plum `#31092D` panel, yellow `#FDE69A` key words.
```
+-----------------+--------------------------------+
| Your finding,   | Method                         |
| key words in    | [step 1]        [step 2]       |
| an accent color |                                |
|                 | takeaway 1      takeaway 2     |
| [illustration   | [figure 1]      [figure 2]     |
|  of the finding]| QR   authors                   |
+-----------------+--------------------------------+
```
The presenter stands beside it and talks from left to right.

## 4b. Presenter, four figures (official SVG)
Landscape, viewBox 1195 × 812 (about 3:2), vector, prints at any size. Edit in Illustrator, Inkscape or Figma.
```
+--------------------+-----------------------------+
| Picture this:      | Takeaway 1      Takeaway 2  |
| Your finding, with | [figure 1]      [figure 2]  |
| key words in an    |                             |
| accent color.      | Takeaway 3      Takeaway 4  |
| [illustration of   | [figure 3]      [figure 4]  |
|  the takeaway]     |                             |
|  ~40% width,       |                             |
|  light tint panel  |                             |
+--------------------+-----------------------------+
```
Each figure gets a one-sentence takeaway above it. Good for walking a visitor through a sequence of results.

## 5. Figure Hero
54 × 36 in, slide 4 of the landscape pack. Colors in the file: dark plum `#31092D` band, light blue `#E1F1F4` ground.
```
+-----------+-----------------------------------------+
| PRESENTER | [illustration]  Teach people SOMETHING  |  dark band with the takeaway
| name      |                 COOL in 5 seconds…      |
| Background+-----------------------------------------+
| Methods   |                                         |
| (flowchart|        [ONE HERO FIGURE]                |
|  boxes)   |                                         |
| Extra     |                                         |
| results   | [QR]                       authors      |
+-----------+-----------------------------------------+
```

## 6. Data Art
54 × 36 in, slide 5 of the landscape pack. The example is Ed Hawkins' warming stripes ("Average global temperature 1850–2018"): a black poster, a short title, one visualization filling the space, a credit and a QR code. Use only when the data picture tells the story by itself.

## 7. Screen 16:9 (added by this skill)
Classic Landscape zones at 1920 × 1080 px for virtual sessions. Clickable links replace the QR code.

---

## Sizing and accessibility (from the official kit's checklist and notes)
- **Takeaway headline at least 72 pt**, large, plain English, bold.
- **Body text at least 24–28 pt**, sans-serif; the Classic notes say never below 28 pt.
- **Lines under 65 characters** for fast reading.
- If the takeaway runs **more than two lines, left-align it**; centered text is slower to read.
- **Contrast at least 4.5:1** (WCAG AA). Never use color alone to carry meaning; pair it with labels. Use colorblind-safe palettes.
- **QR code at least 2.5 × 2.5 in**, high contrast, at eye level (the templates use about 3–4 in). Link it to an accessible HTML summary, the PDF, and high-resolution SVG figures. A multi-link page (for example Linktree) can hold the paper, the poster and contact details.
- Print at the layout's stated size at **300 DPI**.
- Always use the size the conference asks for; the sizes above are the official files' sizes, not requirements.

## Layout FAQ (from the landscape pack)
- **"My intro, methods and results don't fit in the silent bar."** If it doesn't fit, nobody has time to read it. Move things to the ammo bar first, then cut. You're conserving space, not filling it.
- **"I have a really important graph or picture."** Move the QR code to the Silent Presenter and put the graph or picture in the middle.
