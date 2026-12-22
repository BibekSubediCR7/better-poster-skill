# Choosing colors and fonts that match the study

Eight ready-made looks are in `../assets/looks.json`. Each sets five colors and two fonts, and works on every template. All text colors in them pass 4.5:1 contrast.

| Look | Feels | Use for | Evidence |
|---|---|---|---|
| Original | Morrison's own colors | No clear feeling, or the user wants the official design | n/a |
| Calm | quiet, reassuring | Wellbeing, sleep, safe or null results, gentle nature topics | good |
| Serious | sober, weighty | Death, violence, inequality, policy, history | good |
| Trustworthy | steady, clinical | Trials, methods, measurement, infrastructure | weak |
| Hopeful | good news, progress | Something improved, a treatment worked, recovery | mixed |
| Energetic | exciting, surprising | A surprising effect, engineering demos, sport | mixed |
| Playful | light, curious, fun | Children, games, animals, teaching, outreach | mixed |
| Urgent | alarming | A growing harm or risk that needs action | mixed |

## How to suggest one
1. Read the **finding**, not the topic. "Cancer deaths fell by a third" is hopeful. "Cancer deaths rose by a third" is urgent.
2. Ask what a person walking past should feel once they understand it. Name that in one word.
3. Suggest the closest look and one clearly different alternative. Say why in one sentence. The user decides.

## Limits
- **Never let the look claim more than the evidence.** Weak, early or null results get Calm, Serious or Original, not Energetic or Urgent.
- If people were hurt, or the work is about a community's loss, don't use Playful or Energetic.
- Color meanings differ between cultures and fields. If the user says a color is wrong for their audience, believe them.
- Institution colors come first if the user must use them. Add them as a custom look and keep the contrast rules.
- If the key figure already has strong colors, choose a look that doesn't fight them, or redraw the figure in the look's colors.

## Making a custom look
Keep the same keys: `bg` (big color behind the finding), `on` (text on it), `accent` (key words on it), `tint` (light panels), `ink` (headings and rules on white), `head`, `body`, `w`, `wb` (headline weights). Check these pairs reach 4.5:1: `on`/`bg`, `accent`/`bg`, `ink`/white, `ink`/`tint`.
- Calmer: lighter, less saturated, cooler.
- More exciting or playful: more saturated, warmer.
- More serious or alarming: darker.

## What the research says
- **Color.** Bartram, Patra and Stone (CHI 2017) had people build palettes for eight feelings. Calm, playful and positive palettes were lighter; serious, negative and disturbing ones were darker. Exciting, playful and positive palettes were more saturated; calm was the least saturated and used cool hues. Calm had the clearest profile. Exciting, positive and playful overlapped a lot, and trustworthy was the weakest. The study used five-color palettes in simple charts and maps on white backgrounds, not posters.
- **Fonts.** Hazlett, Larson, Shaikh and Chaparro (2013) found that words were judged slightly faster in a font whose personality matched them. Effects were small, the samples were 25 and 22 people, and similar fonts barely differed. Treat the font as support for the color, not as a signal of its own.
- Nobody has tested these exact looks on posters. The mapping is a design suggestion based on the studies above, and the picker exists so that the user can judge by eye.
