# better-poster

A Claude skill that helps you make research posters people actually read, using **Mike Morrison's #betterposter method**.

**Try the layouts live: https://bibeksubedicr7.github.io/better-poster-skill/**

Give it your paper, abstract or results. It writes one plain-language main finding, lays out the rest of the poster around it, keeps the text sounding like you, avoids the "made by AI" look, and checks the result against a 16-point audit.

> **Credit.** The #betterposter idea, its layouts and its principles come from **[Mike Morrison, PhD](https://www.youtube.com/watch?v=1RwJbhkCA58)**. This repo is an independent, unofficial skill built from his public videos, interviews and official templates (which he dedicated to the public domain). It is not made or endorsed by him. If the method helps you, watch his videos and use his official templates, free under CC0, at **[betterposter.scienceux.org](https://betterposter.scienceux.org/)**.

---

## Why this exists

Most conference posters are a paper glued to a wall. People walk past hundreds of them, and the result is hidden in a small box near the bottom.

Morrison's fix, first shared in 2019, turns the poster into a billboard:

- **One sentence in huge type** in the center says what you found.
- A **Silent Presenter** sidebar holds the short version of the study for people who want more.
- An **Ammo bar** holds the extra figures and details you point at while talking.
- A **QR code** links to the full paper.

This skill teaches Claude to apply that method well, including the Generation 2 updates and the main criticisms people have raised.

## What's in the poster (Morrison's elements)

| Zone | Where | What goes in it |
|---|---|---|
| **Main finding** | Center, biggest | One plain-language sentence with key words in bold, one supporting figure, QR code or link |
| **Silent Presenter** | Left sidebar | Title, authors, affiliations; short Background, Question, Methods, Results, Conclusion; limitations |
| **Ammo bar** | Right sidebar | Extra figures and tables, stats, robustness checks, answers to likely questions, references, acknowledgements, contact |
| **QR code / link** | In the billboard | Full paper or preprint, data, code, slides. About 5 in / 13 cm for print; a clickable link for screens |

And the four principles behind it (Generation 2, 2020):

1. **Need to know before nice to know**
2. **Lower cognitive load**
3. **Lower interaction cost**
4. **Plain language over jargon**

Full details: [`better-poster/references/morrison-method.md`](better-poster/references/morrison-method.md)

## Eight layouts to choose from

![The eight poster layouts](better-poster/assets/layouts-overview.png)

| # | Layout | Shape and size | Best for | Based on |
|---|---|---|---|---|
| 1 | Figure Hero | 54 × 36 in | One figure proves the finding | Morrison's template pack |
| 2 | Presenter | 54 × 36 in | A finding, a method and one or two results | Morrison's template pack |
| 3 | Presenter, four figures | About 3:2, any size | Three or four results | Morrison's official SVG |
| 4 | Data Art | 54 × 36 in | One striking visualization | Morrison's template pack |
| 5 | Original (Classic Landscape) | 54 × 36 in | The 2019 design | Morrison's template pack |
| 6 | Classic Portrait | A0 | Tall boards, two main results | Morrison's official file |
| 7 | Portrait v2 | A0 | Photo-heavy or field work | Morrison, Schäfer and Lai (Doctors Without Borders) |
| 8 | Screen 16:9 | 1920 × 1080 px | Virtual sessions and ePosters | Added by this skill |

Layouts 1–7 were rebuilt by opening Morrison's official files from [betterposter.scienceux.org](https://betterposter.scienceux.org/) and measuring their zones, sizes, fonts and colors. His files are public domain (CC0), and the originals are included in [`official-templates/`](official-templates/). Details and wireframes: [`layouts.md`](better-poster/references/layouts.md).

## See your poster before it's built

**[Try your own finding on every layout](https://bibeksubedicr7.github.io/better-poster-skill/choose.html).** Type your finding, pick a layout, pick a look, change any color or font yourself, and copy your choice into the chat. When you use the skill, it fills this page with your finding and suggests a layout and a look first.

![The same poster in eight looks](better-poster/assets/looks-overview.png)

Each look is a set of colors and fonts matched to a feeling: calm, serious, trustworthy, hopeful, energetic, playful, urgent, or Morrison's originals. The mapping is based on color and font research, but nobody has tested these exact looks on posters. [`looks.md`](better-poster/references/looks.md) says which parts have good evidence and which don't.

## What the skill does

1. **Asks only what it can't guess:** print or screen, size, audience, output format, required colors. You can skip any of it.
2. **Writes the main finding first:** 5–10 candidate sentences, scoped honestly to the evidence.
3. **Shows you the choices:** your finding on every layout and in every look, with a suggestion and the reason for it.
4. **Picks one supporting figure from your paper.** It uses your own figure by default. It redraws one only from exact numbers in your tables or data, never by guessing from a picture, and tells you which it did.
5. **Humanizes the text:** no hype words, no em dashes, no AI-style phrasing. It uses a humanizer skill if you have one.
6. **Fills the sidebars or panels** the layout has.
7. **Builds the poster** as PowerPoint, LaTeX, HTML/PDF, Figma, Canva steps, or plain text.
8. **Audits it** with [`checklist.md`](better-poster/references/checklist.md).
9. **Writes your pitches:** a 10-second and a 1-minute version.

It also covers virtual posters (links instead of QR codes) and answers the common objections, such as "not enough methods".

## Install

### Claude apps (claude.ai, desktop, mobile)
1. Download `better-poster.zip` from the [Releases](../../releases) page, or zip the `better-poster/` folder yourself.
2. Upload it wherever your Claude app lets you add custom skills. Availability depends on your plan and your organization's settings.

### Claude Code
Copy the folder into your skills directory:

```bash
# personal (all projects)
cp -r better-poster ~/.claude/skills/

# or just one project
cp -r better-poster .claude/skills/
```

### Other AI agents and chatbots (ChatGPT, Gemini, Copilot, Cursor, and others)
The skill is plain Markdown, so it works anywhere you can give an AI a file or instructions:

- **Quickest:** download [`better-poster/SKILL.md`](better-poster/SKILL.md) and upload it to the chat, or paste its text, then ask for your poster. This alone is enough to get the method, the questions, the writing and design rules, and the audit. It just won't have the HTML templates and reference files.
- **Full skill (recommended):** download `better-poster.zip` from the [Releases](../../releases) page (about 0.6 MB) and upload it. It has `SKILL.md` plus the references, checklist, layout picture and the picker and all eight templates, and fits easily under the usual 25 MB upload limit.
- **Not the whole repo zip:** the green **Code → Download ZIP** includes Morrison's original template files and is about 57 MB, too big for most AI chat uploads. Use it only if you want his PowerPoint and SVG files on your computer.
- **Coding agents:** put the `better-poster/` folder in your project and point the agent to `SKILL.md` (for example in `AGENTS.md` or your rules file).

## Use it

Just ask:

- "Make a poster from this paper using the better poster method."
- "Turn my abstract into a #betterposter for a 48×36 inch print."
- "Review my poster and tell me what to fix."
- "Write five main-finding sentences for these results."
- "I have a 5-minute virtual poster slot. Build a 16:9 poster and a pitch."

## Repo layout

```
better-poster/                        the skill (this folder is what you install)
├── SKILL.md
├── references/
│   ├── morrison-method.md            background, versions, evidence, critiques
│   ├── layouts.md                    the layouts, measured from the official files
│   ├── looks.md                      colors and fonts matched to the study, with evidence
│   ├── checklist.md                  16-point poster audit
│   └── sources.md                    links to Morrison's site, videos, templates and studies
└── assets/
    ├── picker.html                   choose a layout and look with your own finding
    ├── layouts.json, looks.json      the options shown in the picker
    ├── layouts-overview.png, looks-overview.png
    ├── template-classic-landscape.html   54 × 36 in
    ├── template-classic-portrait.html    A0
    ├── template-portrait-v2.html         A0
    ├── template-presenter.html           54 × 36 in
    ├── template-presenter-4up.html       54 × 36 in
    ├── template-figure-hero.html         54 × 36 in
    ├── template-data-art.html            54 × 36 in
    └── template-screen-16x9.html         1920 × 1080 px
official-templates/                   Mike Morrison's original files (CC0), unchanged
tools/                                builds the picker from the templates
choose.html                           the picker, on the website
examples/
└── main-finding-rewrites.md          before/after title rewrites
```

## Templates

**HTML (works anywhere):** each layout has an editable template in [`better-poster/assets/`](better-poster/assets/). Open one in Chrome or Edge, replace the bracketed text, swap the placeholder boxes for your figures, then **Print → Save as PDF** (margins: none, background graphics: on). The PDF comes out at true poster size; ask the print shop for 300 DPI.

**PowerPoint, Keynote, Illustrator, Figma:** use Morrison's originals in [`official-templates/`](official-templates/), or get the newest versions and other languages from [his site](https://betterposter.scienceux.org/). Tip from his landscape file: download it and open it on your computer to see the right colors and fonts.

![Preview of the screen template](docs/template-preview.png)

## Honest limits

- The method is popular, not settled. A field study found attendees understood billboard posters' main message better but trusted traditional posters more on methods. The skill compensates with a visible methods summary and limitations.
- Some conferences require traditional formats. Check the rules first.
- An AI can draft your poster, but the finding and the numbers are your responsibility. Check every figure against your paper.

## Contributing

Ideas, fixes and examples are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

- **Mike Morrison, PhD**: creator of #betterposter, its layouts and its principles. [Official site and templates](https://betterposter.scienceux.org/), [Generation 1 video](https://www.youtube.com/watch?v=1RwJbhkCA58), [Generation 2 video](https://www.youtube.com/watch?v=SYk29tnxASs).
- **Rieke Schäfer and Michael Lai**: co-authors, with Morrison, of the Doctors Without Borders portrait template.
- Community work this skill learned from: the APA, Cochrane, MIT CommLab (#evenbetterposter), the LaTeX template authors, and the researchers who studied the format. Full list in [CREDITS.md](CREDITS.md).
- Skill written by **[Bibek Subedi](https://github.com/BibekSubediCR7)**.

## License

The skill text and the HTML templates are under the [MIT License](LICENSE). The files in [`official-templates/`](official-templates/) are Mike Morrison's (with Rieke Schäfer and Michael Lai for the Doctors Without Borders portrait), dedicated to the public domain under CC0 1.0. His videos remain under their own terms.
