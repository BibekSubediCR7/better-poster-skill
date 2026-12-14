---
name: better-poster
description: Design, write, or critique academic and research conference posters using Mike Morrison's #betterposter (billboard / Poster 2.0) method. Use for any research poster, ePoster, poster audit, or paper-to-poster conversion.
---

# Better Poster

A skill for making research posters the #betterposter way, the approach created by **Mike Morrison, PhD** (organizational psychologist and UX researcher). This skill is an independent, unofficial guide built from his public videos, interviews and his official templates, which he dedicated to the public domain (CC0). It is not made or endorsed by him. See `references/sources.md`.

Use it whenever someone wants to make, rewrite, convert (paper → poster), or review a research poster, physical or virtual.

Read `references/morrison-method.md` for the full background, `references/layouts.md` for the layout menu, and `references/checklist.md` for the audit list. Starter templates for each layout are in `assets/` (see Step 8). Morrison's own official files are free (CC0) at https://betterposter.scienceux.org/ and are copied in the repo's `official-templates/` folder.

## 1. The idea in brief

Morrison's case against the traditional poster:

- It is a wall of text that takes around ten minutes to read, in a hall where people walk past hundreds of posters. He treats that reading time as the main failure.
- Most of the text is never read. Dense posters look rigorous mainly because they look like effort (the affect heuristic).
- A poster cannot be as detailed as a paper, so it should stop trying.

His alternative: the poster is a **billboard and a conversation starter**. A person walking by should learn the main finding in seconds, even if they never stop. People who do stop should ask better questions. One thing communicated well beats a thousand things communicated badly.

### Four UX principles behind it (Generation 2, 2020)

Morrison grounded the design in Nielsen Norman Group usability principles. Use them for every decision:

1. **Need to know before nice to know.** The most important information comes first and biggest.
2. **Lower cognitive load.** Remove whatever does not help understanding.
3. **Lower interaction cost.** Less walking up close, squinting, or hunting for the result.
4. **Plain language over jargon.** It is read faster, by experts too.

His templates are a starting point. Version 1 (2019) was a deliberate reset to the bare minimum. Version 2 (2020) brought back larger figures and more data after fair criticism, and shared the principles so people can build their own layouts.

## 2. What goes on the poster

### A. Main finding (the center "billboard")
- One complete sentence, two at most, stating the key result in plain language. Huge type on a solid background in the center of the poster.
- **Bold the key words**, so reading only the bold still gives the message.
- It replaces the academic title as the biggest element. Readable from about 3 m (10 ft).
- One supporting figure under or beside it that shows the sentence is true (Generation 2 encourages this).
- A QR code (print) or link (screen) to the full paper.
- Honest: no overclaiming, no hype. It informs; it does not advertise.

### B. Silent Presenter bar (left side)
Presents the work while you are busy or away. On the left because presenters usually stand on the right.
- Academic title, presenter, authors, affiliations. Bold the first name of whoever presents in person; never split a name across two lines.
- Short Background ("Who cares?" in the fastest, most brutal way), Question, Methods, Results, Conclusion as skimmable bullets with bold lead-ins. Well under about 500 words.
- No color in the sidebars except inside graphs and figures; color there pulls eyes away from the center (Morrison's template notes).
- Never below 28 pt at print size; if there's spare space, make the text bigger until it fills.
- Methods shown visually where possible (flow diagram, sample size, measures).
- Limitations.

### C. Ammo bar (right side)
Material you point at during conversations: extra figures and tables, correlation tables, statistics, robustness checks, extra nuance you worry about leaving out, answers to likely questions, short references, acknowledgements, funding, contact, logo. Morrison's note: "Keep it messy! This section is just for you." Some groups renamed it (APA's version calls it "Wonkville").

### D. QR code or link
- Points to the full paper or preprint, plus data, code, slides and contact.
- Print: at least 2.5 × 2.5 in, high contrast, at eye level (official checklist); the official templates use about 3–4 in, and a 2019 update used about 5 in for scanning from about 4 ft. Label it ("Take a picture to download the full paper") and test it before printing.
- For accessibility, link to an accessible HTML summary, the PDF and high-resolution SVG figures. A multi-link page can hold the paper, poster and contact details.
- If one graph or picture really matters, move the QR code to the Silent Presenter and put the graph in the middle (Morrison's FAQ).
- Screen or ePoster: use clickable links instead of a QR code. Virtual posters can use their own formats (scrolling, flip-through, animation).

### Design for three kinds of visitor
| Visitor | Time | Must get |
|---|---|---|
| Walk-by | 3–10 s | The main finding (bold words) |
| Stop and skim | 30 s – 1 min | Supporting figure and Silent Presenter headings |
| Deep reader | 5 min+ | Methods, Ammo bar, the paper via QR/link, a talk with you |

### Layouts
Seven options. Layouts 1–6 follow Morrison's official files (CC0); wireframes, measured sizes, fonts and colors are in `references/layouts.md`, and a picture of all seven is in `assets/layouts-overview.png`:

1. **Classic Landscape** (the original; 54 × 36 in): Silent Presenter | dark billboard with a left-aligned finding, key figure and QR | Ammo bar. The default.
2. **Classic Portrait** (A0): dark takeaway band on top, title, background box, two results with takeaway lines over figures, methods with tags and numbered steps, limitation box, dark footer with QR and authors.
3. **Portrait v2** (A0; made with Doctors Without Borders by Morrison, Rieke Schäfer and Michael Lai): navy takeaway band with poster number, title and background box, two figures each with a takeaway above, "Methods & Additional Results" with small linked figures, limitations box, footer.
4. **Presenter** (about 3:2, vector): takeaway and an illustration in a tinted left panel; four figures on the right, each with its own takeaway sentence. For walking people through results.
5. **Figure Hero** (54 × 36 in): narrow sidebar with presenter, background, methods flowchart and extra results; a dark band with the takeaway; one hero figure filling the rest.
6. **Data Art** (54 × 36 in): one striking visualization, a short title, credit and QR.
7. **Screen 16:9** (added by this skill): Classic zones at 1920 × 1080 px for virtual sessions, with links instead of QR.

A quote-style finding also works for case studies and qualitative work. Always check the conference's required size and orientation first.

## 3. Workflow

### Step 1: Ask a few questions first (all optional)
Before building, ask the user these questions in one go. Use a multiple-choice question tool if the agent has one (for example AskUserQuestion); otherwise ask in one short message. Show the layout menu with them: the picture `assets/layouts-overview.png` if images can be shown, else the table from `references/layouts.md`. Say they can skip any question.

Skip a question if the user already answered it or attached material that answers it. Ask once; never send a second round. If they skip or don't reply, use the default and say which defaults you used.

| Question | Choices | Default if unanswered |
|---|---|---|
| 1. Which layout? | Classic Landscape · Classic Portrait · Portrait v2 · Presenter · Figure Hero · Data Art · Screen 16:9 | Classic Landscape for print; Screen 16:9 for virtual |
| 2. Print or screen, and what size? | Conference size (ask them to paste it) · 54 × 36 in · A0 portrait · 48 × 36 in · 1920 × 1080 screen | The chosen layout's official size |

If the question tool allows only four choices per question, offer the four most likely layouts (Classic Landscape, Classic Portrait, Presenter, Screen 16:9) and mention the others in the question text.
| 3. Who is the audience? | Specialists in my subfield · Mixed scientific audience · General public | Mixed scientific audience |
| 4. What output? | PowerPoint · LaTeX · HTML/PDF · Figma · Canva steps · Text only | HTML/PDF (or the Design/Slides tool the agent has) |
| 5. Colors? | My institution's colors (give them) · Take them from my main figure · Choose for me | Choose from the subject and key figure (Step 7) |

Also make sure you have the paper, abstract or results. That one is required: if it's missing, ask for it.

### Step 2: Write the main finding first
This is the real work. Draft 5–10 candidates, then refine with the user.
- One idea, one full sentence with a verb. It answers "What did you find, and why should a passer-by care?"
- Words a smart non-specialist in the broader field understands. Spell out or drop acronyms.
- Direction and size where possible ("cut errors by a third" beats "had a significant effect").
- Scoped to the evidence: population, setting, design. No causal words for correlational results.
- About 10–20 words, with 2–4 words in bold.
- Test: from 3 m, does the bold alone carry it?

See `examples/main-finding-rewrites.md` for before/after pairs.

### Step 3: Pick the one supporting figure
The single chart that proves the sentence, redrawn for distance: large labels, labels on the data instead of a legend, the accent color only on the part that proves the claim, no gridlines or decoration.

Every figure on the poster gets a **takeaway above it**: a sentence saying what to learn, not a label. "Shows happiness going up", not "Happiness over time" (Morrison's Portrait v2). A caption below is optional. People look at the top-left first, so the most important figure goes there in portrait layouts. Photos of data collection or results are quick to read and powerful.

### Step 4: Humanize every word
All copy (finding, sidebars, captions, pitch scripts) should read like the researcher wrote it. If a humanizer skill is available (for example `humanizer`), load it and apply it to every text block. Either way, apply these rules:
- No "not X but Y" contrasts, forced groups of three, dramatic one-line closers, or "Key insight:" style labels.
- No hype words: crucial, pivotal, novel, groundbreaking, robust, leverage, delve, unlock, landscape, comprehensive, seamless, cutting-edge.
- No em dashes. Use commas, colons or full stops.
- Short plain sentences. Numbers instead of adjectives.
- Keep the author's own names for datasets, methods and models.
- Pitch scripts should sound spoken: contractions, short clauses.

### Step 5: Fill the Silent Presenter bar
Background (1–2 bullets) → Question → Methods (who, what, how; a small diagram if possible) → Results (key numbers with uncertainty) → Conclusion → Limitations. If it doesn't fit, there is too much text.

### Step 6: Fill the Ammo bar
The 2–4 figures or tables you'll reach for in conversation, robustness checks, answers to expected questions, short references, acknowledgements, funding, contact.

### Step 7: Visual design that does not look AI-generated
Basics:
- Hierarchy by size: main finding ≫ section headings > body. Body text should be readable at 1–2 m at print size (a general readability rule, not Morrison's). Preview at 100%.
- Generous white space (some guides suggest up to 40%). Align to a grid.
- Remove logo banners, repeated titles, clip-art, full abstracts and long reference lists.
- Text contrast at least 4.5:1. Never rely on red versus green alone.

**Color comes from the work.**
- Take the palette from something real: the institution's colors, the subject or country (muted), the key figure, or printed references such as journal covers, transit maps or Swiss posters.
- One dominant color for the billboard, one neutral ground, one accent used only where the finding is. Three colors at most, plus black, white and grey.
- Avoid default AI palettes: teal with orange, purple-to-blue gradients, navy with neon cyan, cream with clay and serif, pastel candy sets. If the palette would suit any topic, change it.
- Flat fills only. No gradients, glows, glass effects, see-through white boxes, drop shadows or blurred blobs.
- Slightly muted tones look designed. Fully saturated primaries look like a template.

**Type with character.**
- Morrison's own templates use Lato, Segoe UI and Noto Sans; keeping a template's font is fine. When choosing fresh, don't put Inter, Roboto, Poppins or Montserrat on everything. Pick a pairing that fits the field, such as IBM Plex Sans, Source Sans 3, Work Sans, Public Sans or Archivo for the billboard, or a serif like Source Serif 4, Literata or Fraunces for humanities and social science. For Devanagari and other scripts, use a family that covers them (Noto Sans Devanagari, Mukta, Hind).
- Tight line spacing on the big sentence (1.05–1.15), normal on body text (1.35–1.5).
- Emphasize with weight and color, not underlines, highlight boxes or capitals.
- One heading style, used the same way everywhere. Few all-caps labels.

**Layout without the dashboard look.**
- No identical rounded cards around every block, no decorative pill tags or colored left-border cards added just for style, no icon on every bullet, no emoji. (Elements that are part of Morrison's layouts, such as method-type tags in Classic Portrait or the takeaway rules in Portrait v2, are fine.)
- Small or no corner rounding. Separate sections with thin rules and white space.
- Let one element dominate. Asymmetry is fine. Not everything needs a box.
- Charts plain and editorial: labels on the data, no 3D, no rounded bar tops, thin axes, grey for context and the accent only on what proves the claim.
- Real content only: no stock photos, AI illustrations or decorative icons standing in for data. Morrison does suggest one meaningful "hat" icon or illustration that reinforces the finding at a glance, and an on-theme background photo if text contrast stays high.
- If the takeaway runs more than two lines, left-align it; centered text is slower to read.
- Morrison's design notes: design is about directing attention, not making things pretty; good design feels like problem-solving; deleting things is a good sign; "when it looks too simple to represent the amount of time you put into it, you're done."

**Self-check:** would a viewer guess "made with AI"? Look for gradients, teal and orange or purple palettes, rounded cards everywhere, emoji or bullet icons, one generic sans font throughout, three identical columns, hype words. Fix each one.

### Step 8: Build
Build at the size from Step 1. HTML starter templates, rebuilt from Morrison's official files, print to PDF at true size:

| Layout | HTML template | Official file (in `official-templates/` of the repo, and on his site) |
|---|---|---|
| Classic Landscape | `assets/template-classic-landscape.html` (54 × 36 in) | `classic-landscape-v1-en.pptx`, slide 6 |
| Classic Portrait | `assets/template-classic-portrait.html` (A0) | `classic-v1-en.pptx` |
| Portrait v2 | `assets/template-portrait-v2.html` (A0) | `doctors-without-borders-portrait-v2-en.pptx` |
| Presenter | `assets/template-presenter.html` (54 × 36 in) | `presenter-v1-en.svg` |
| Figure Hero | `assets/template-figure-hero.html` (54 × 36 in) | `classic-landscape-v1-en.pptx`, slide 4 |
| Data Art | `assets/template-data-art.html` (54 × 36 in) | `classic-landscape-v1-en.pptx`, slide 5 |
| Screen 16:9 | `assets/template-screen-16x9.html` (1920 × 1080 px) | (none) |

For PowerPoint, Keynote, Illustrator, Inkscape or Figma, use Morrison's official file for the layout and give the user the filled-in text by zone. If you can edit `.pptx` files, you can fill his file directly. Print at 300 DPI. To change a template's size, edit the `@page` size and the `.poster` width and height together. For code-built formats, render a preview image and look at it before delivering. Leave clear placeholders for real figures, links and QR codes.

### Step 9: Audit
Run `references/checklist.md` and report fixes, the main finding first.

### Step 10: Presenting tips
- A 10-second pitch and a 1-minute pitch, both opening with the main finding.
- Stand to the right and point to the Ammo bar while talking.
- Ask visitors what they work on, then pitch at their level.
- Bring a phone or tablet with extra figures; small cards with the QR code help.
- Morrison asked people to share their posters with #betterposter.

## 4. Answering the critics

The method is popular but contested. Good posters address the main objections:

- **"Not enough methods or rigor."** In a two-conference field study, attendees preferred billboard posters for getting the main message (82%) and for looks, but preferred traditional posters for methods and rigor (67%). Always include a scannable methods summary and limitations.
- **"Figures are squeezed into tiny sidebars."** Use the Generation 2 central-figure layout. Never shrink data until it's unreadable. Image-heavy work (microscopy, maps) needs real space.
- **"It looks like an advert."** Keep the finding sober and precise, with numbers and uncertainty.
- **"It wastes space."** The center should hold the finding and its evidence, not empty color.
- **Field norms.** Some conferences expect traditional formats. Check the rules and adapt; hybrids such as MIT CommLab's "#evenbetterposter" keep the sentence title and add more data panels. Sketch two or three layouts before choosing.

Morrison's own early evidence (eye tracking and conference surveys) favored his design, and presenters said it was faster to make and led to more conversations. He calls that evidence preliminary, so don't oversell it.

## 5. What to deliver

1. The chosen main finding, plus 2–3 alternatives.
2. All poster text by zone: Billboard, Silent Presenter, Ammo bar, link/QR target.
3. The built poster at the right size, previewed.
4. Notes on how the key figure was redrawn.
5. 10-second and 1-minute pitch scripts.
6. Audit results from the checklist.

Keep the spirit: ruthless priorities, plain words, honesty about the evidence, and design for the person walking past.
