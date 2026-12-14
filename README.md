# better-poster

A Claude skill that helps you make research posters people actually read, using **Mike Morrison's #betterposter method**.

Give it your paper, abstract or results. It writes one plain-language main finding, lays out the rest of the poster around it, keeps the text sounding like you, avoids the "made by AI" look, and checks the result against a 16-point audit.

> **Credit.** The #betterposter idea, its layouts and its principles come from **[Mike Morrison, PhD](https://www.youtube.com/watch?v=1RwJbhkCA58)**. This repo is an independent, unofficial skill built from his public videos, templates and interviews. It is not made or endorsed by him. If the method helps you, watch his videos and use his official templates, free under CC0, at **[betterposter.scienceux.org](https://betterposter.scienceux.org/)**.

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

## Six layouts to choose from

![The six poster layouts](better-poster/assets/layouts-overview.png)

| # | Layout | Shape and size | Best for |
|---|---|---|---|
| 1 | Classic Landscape | 54 × 36 in, 3:2 | Most research; the default |
| 2 | Classic Portrait | A0, 33.1 × 46.8 in | Text-rich work, tall boards |
| 3 | Presenter | Landscape, any size | Talking people through it |
| 4 | Hero figure | Either | One figure carries the result |
| 5 | Multiple findings | Either | 2–3 truly parallel results |
| 6 | Screen 16:9 | 1920 × 1080 px | Virtual sessions and ePosters |

Layouts 1–3 are based on the three official layouts on Morrison's site, [betterposter.scienceux.org](https://betterposter.scienceux.org/), with the same names and sizes. Layouts 4 and 5 come from his Generation 2 video. The templates in this repo are original starter versions in HTML that print to PDF at true size; his own `.pptx` and `.svg` files are on his site. Wireframes and sizing rules: [`layouts.md`](better-poster/references/layouts.md).

## What the skill does

1. **Asks a few quick questions first:** layout, size, print or screen, audience, output format and colors. It shows the layout picture with them. Every question can be skipped; it uses sensible defaults and tells you which.
2. **Writes the main finding first:** 5–10 candidate sentences, scoped honestly to the evidence.
3. **Picks one supporting figure** and says how to redraw it for distance.
4. **Humanizes the text:** no hype words, no em dashes, no AI-style phrasing. It uses a humanizer skill if you have one.
5. **Fills the Silent Presenter and Ammo bars.**
6. **Designs without the AI look:** colors taken from your work, type with character, no gradients, glass effects, emoji or rounded cards everywhere.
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

- **Quickest:** download [`better-poster/SKILL.md`](better-poster/SKILL.md) and upload it to the chat, or paste its text, then ask for your poster.
- **Everything:** download the whole repo as a zip (green **Code** button → **Download ZIP**) and upload it. The zip is well under 1 MB, far below the usual 25 MB upload limit, so it fits in most AI tools. This includes the references, checklist and template.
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
better-poster/
├── SKILL.md                         the skill itself
├── references/
│   ├── morrison-method.md           background, versions, evidence, critiques
│   ├── checklist.md                 16-point poster audit
│   └── sources.md                   links to Morrison's videos, templates and studies
│   ├── layouts.md                   the six layouts: sizes, wireframes, when to use each
└── assets/
    ├── layouts-overview.png         picture of all six layouts
    ├── template-classic-landscape.html    54 × 36 in
    ├── template-classic-portrait.html     A0
    ├── template-presenter.html            48 × 27 in
    ├── template-hero-figure.html          54 × 36 in
    ├── template-multiple-findings.html    54 × 36 in
    └── template-screen-16x9.html          1920 × 1080 px
examples/
└── main-finding-rewrites.md         before/after title rewrites
```

## Starter templates

Each layout has an editable HTML template in [`better-poster/assets/`](better-poster/assets/). Open one in Chrome or Edge, replace the bracketed text, change the four colors at the top to colors from your own work, then **Print → Save as PDF** (margins: none, background graphics: on). The PDF comes out at true poster size, ready for a print shop.

These are original templates, not Morrison's files. For PowerPoint or Illustrator versions, use his official templates at [betterposter.scienceux.org](https://betterposter.scienceux.org/).

![Preview of the screen template](docs/template-preview.png)

## Honest limits

- The method is popular, not settled. A field study found attendees understood billboard posters' main message better but trusted traditional posters more on methods. The skill compensates with a visible methods summary and limitations.
- Some conferences require traditional formats. Check the rules first.
- An AI can draft your poster, but the finding and the numbers are your responsibility. Check every figure against your paper.

## Contributing

Ideas, fixes and examples are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

- **Mike Morrison, PhD**: creator of #betterposter, its layouts and its principles. [Official site and templates](https://betterposter.scienceux.org/), [Generation 1 video](https://www.youtube.com/watch?v=1RwJbhkCA58), [Generation 2 video](https://www.youtube.com/watch?v=SYk29tnxASs).
- Community work this skill learned from: the APA, Cochrane, MIT CommLab (#evenbetterposter), the LaTeX template authors, and the researchers who studied the format. Full list in [CREDITS.md](CREDITS.md).
- Skill written by **[Bibek Subedi](https://github.com/BibekSubediCR7)**.

## License

The skill text and templates in this repo are under the [MIT License](LICENSE). Mike Morrison's official templates are not included here; they are free under CC0 on [his site](https://betterposter.scienceux.org/). His videos remain under their own terms.
