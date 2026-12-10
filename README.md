# IBW brand skill

A skill that lets an AI agent design India Blockchain Week pieces on brand: posts, covers, stage screens, print and documents. It holds the rules, official logos, the Jost font, templates and a colour checker.

## Use it

**Claude (app or web):** download `ibw-brand.skill` from [Releases](../../releases/latest) and upload it where you manage your skills.

**Claude Code:**

```bash
git clone https://github.com/abhijithof/ibw-brand-skill ~/.claude/skills/ibw-brand
```

**Other AI tools:** download `ibw-brand.zip` from Releases, attach it, and ask the agent to read `SKILL.md` first.

Then ask for the piece and give the real details, for example: "Make a 1080 x 1350 IBW speaker post. Name, role, company and photo attached."

## What is inside

| Path | What |
|---|---|
| `SKILL.md` | The rules and the workflow. Start here |
| `references/` | Logo, light and pattern, digital formats, print and documents |
| `assets/` | Logos (SVG, PNG), Jost, pattern, backgrounds, real 2026 pieces as examples |
| `templates/` | Speaker, keynote, sponsor, event cover, campaign, announcement |
| `scripts/` | `render.py` exports a PNG from a template, `check.py` measures the colour |

The scripts need `pip install playwright pillow numpy` and `playwright install chromium`.

Some rules still wait for team approval. They are listed under "Not decided yet" in `SKILL.md`.

Jost is licensed under the SIL Open Font License (`assets/fonts/OFL.txt`). The logos, photos and partner marks belong to their owners and are for IBW work only.
