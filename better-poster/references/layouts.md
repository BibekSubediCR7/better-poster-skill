# Choosing a layout

Mike Morrison's official #betterposter site, **https://betterposter.scienceux.org/**, offers three downloadable layouts. All three are designed by him and released under **CC0 1.0** (public domain, free to use and change). This skill adds two variants from his Generation 2 video and one screen layout for virtual sessions.

Show this menu to the user (as text, or the picture `../assets/layouts-overview.png`) before asking which one they want. If they don't choose, pick from the "Use when" column.

| # | Layout | Shape and size | Use when | Official file |
|---|---|---|---|---|
| 1 | **Classic Landscape** | Landscape, 54 × 36 in (137 × 91 cm), 3:2 | General research; balancing finding, methods and data. Morrison's original format and the default. | `.pptx` on the site |
| 2 | **Classic Portrait** | Portrait, A0, 33.1 × 46.8 in (84.1 × 118.9 cm), about 1:1.41 | Text-rich research, or the conference board is taller than wide | `.pptx` on the site |
| 3 | **Presenter** | Landscape, vector, prints at any size | You'll be standing and talking; strong, high-contrast figures plus a briefing panel to talk from | `.svg` on the site |
| 4 | **Hero figure** (Gen 2 variant) | Either orientation | One figure carries the result (a map, an image, a striking chart) | This skill's templates |
| 5 | **Multiple findings** (Gen 2 variant) | Either orientation | 2–3 genuinely parallel results, each with its own figure | This skill's templates |
| 6 | **Screen 16:9** | 1920 × 1080 px | Virtual sessions, screen sharing, ePoster kiosks, social media | This skill's templates |

The site's own descriptions: Classic Portrait is "the original #BetterPoster template" with a plain-language takeaway header; Classic Landscape has "an expansive plain-language takeaway billboard"; Presenter is "a hybrid layout giving the presenter an interactive briefing panel and high-contrast figures." The zone diagrams below are this skill's reading of those layouts, not official specifications. Open the official files for exact placement.

## Wireframes

### 1. Classic Landscape (3:2)
```
+-----------+-----------------------------+-----------+
| SILENT    |                             |  AMMO     |
| PRESENTER |   MAIN FINDING              |  BAR      |
| title     |   one sentence, huge,       |  extra    |
| authors   |   key words in bold         |  figures  |
| question  |                             |  tables   |
| methods   |   [supporting figure]       |  Q&A      |
| results   |                             |  refs     |
| limits    |   [QR] link to paper        |  contact  |
+-----------+-----------------------------+-----------+
```

### 2. Classic Portrait (A0)
```
+---------------------------------------+
| title · authors · affiliation         |
+---------------------------------------+
|                                       |
|   MAIN FINDING                        |
|   one sentence, huge, bold words      |
|                              [QR]     |
+---------------------------------------+
|   [supporting figure, full width]     |
+-------------------+-------------------+
| SILENT PRESENTER  | AMMO BAR          |
| question, methods | extra figures,    |
| results, limits   | Q&A, refs, contact|
+-------------------+-------------------+
```

### 3. Presenter (landscape)
```
+---------------------+-------------------------------+
|                     |  [figure 1]     [figure 2]    |
|  MAIN FINDING       |  high contrast, big labels    |
|  one sentence,      +-------------------------------+
|  huge, bold words   |  BRIEFING PANEL               |
|                     |  methods in brief, numbers to |
|  title · authors    |  point at while talking  [QR] |
+---------------------+-------------------------------+
```

### 4. Hero figure (Gen 2)
```
+-----------+-----------------------------+-----------+
| SILENT    |  MAIN FINDING (one line)    |  AMMO     |
| PRESENTER +-----------------------------+  BAR      |
|           |                             |           |
|           |   [ONE LARGE FIGURE]        |           |
|           |                             |           |
|           |                      [QR]   |           |
+-----------+-----------------------------+-----------+
```

### 5. Multiple findings (Gen 2)
```
+-----------+---------------------------------------+
| SILENT    | FINDING 1 sentence | [figure 1]       |
| PRESENTER +--------------------+------------------+
|           | FINDING 2 sentence | [figure 2]       |
|           +--------------------+------------------+
|           | FINDING 3 sentence | [figure 3]  [QR] |
+-----------+---------------------------------------+
```
Only use this when the results are truly separate. If one finding matters most, use one finding.

### 6. Screen 16:9
Same zones as Classic Landscape at 1920 × 1080 px. Clickable links instead of a QR code.

## Size and type rules
- Always use the size the conference asks for. The sizes above are the official files' sizes, not requirements.
- Main finding above 72 pt at print size (ScienceUX accessibility guidance). On a 54 × 36 in poster, 120–180 pt works well.
- Body text in the sidebars around 28–36 pt at print size; never below 24 pt.
- Text contrast at least 4.5:1 (WCAG AA).
- For accessibility, the QR code can also link to a screen-reader-friendly HTML summary, an audio description and high-resolution SVG plots.
- Portrait and landscape at the same size hold about the same amount; portrait boards make side-by-side sidebars narrow, so stack them.
