<p align="center">
  <img src="assets/social-card.jpg" alt="The 4-Bar Hook: a free AI agent skill by Mr. CAP" width="100%">
</p>

<h1 align="center">CAPISM Skills</h1>

<p align="center">
  <b>Agent skills by Mr. CAP. Built with AI, for AI.</b><br>
  Works in Claude Code, OpenAI Codex, Cursor, Gemini CLI, GitHub Copilot and every tool that reads the open Agent Skills format.
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-FF2E63?style=for-the-badge" alt="MIT license"></a>
  <a href="https://skills.sh/bjoyce1/capism-skills"><img src="https://skills.sh/b/bjoyce1/capism-skills" alt="skills.sh installs"></a>
  <img src="https://img.shields.io/badge/skills-1-B23BFF?style=for-the-badge" alt="1 skill">
  <img src="https://img.shields.io/badge/price-free-5B5CFF?style=for-the-badge" alt="Free">
</p>

---

## Install in one line

**Any agent** (Claude Code, Codex, Cursor, Gemini CLI, Copilot and more):

```bash
npx skills add bjoyce1/capism-skills
```

**Claude Code plugin marketplace:**

```
/plugin marketplace add bjoyce1/capism-skills
/plugin install four-bar-hook@capism-skills
```

<details>
<summary><b>Manual install</b> (copy one folder)</summary>

Copy `plugins/four-bar-hook/skills/four-bar-hook/` into your tool's skills folder and restart the tool.

| Tool | Personal (all projects) | Per project |
|---|---|---|
| Claude Code | `~/.claude/skills/four-bar-hook/` | `.claude/skills/four-bar-hook/` |
| OpenAI Codex | `~/.codex/skills/four-bar-hook/` | `.agents/skills/four-bar-hook/` |
| Gemini CLI | `~/.gemini/skills/four-bar-hook/` | `.gemini/skills/four-bar-hook/` |
| GitHub Copilot | `~/.copilot/skills/four-bar-hook/` | `.github/skills/four-bar-hook/` |
| Cursor | `~/.cursor/skills/four-bar-hook/` | `.cursor/skills/four-bar-hook/` |

Windows: `~` is your user folder, for example `C:\Users\you\.claude\skills\`.
</details>

---

## The 4-Bar Hook

In music, the hook is the part you can't get out of your head, and it's usually four bars. A video hook works the same way: four tight lines in the first 15 seconds.

| Bar | Move | Job |
|:-:|---|---|
| **1** | **Name It** | Say what it's about in the first few words. Spoken, on screen and in the captions at once. |
| **2** | **Bait It** | Give a specific reason to want the next line: **Receipts**, **Pain or Gain**, or a **Plot Twist**. |
| **3** | **Flip It** | Flip what they expect, like flipping a sample. They lean one way, you take them another. |
| **4** | **Lock It** | Map the payoff and save the best for last, so they stay for the whole video, not just the first few seconds. |

Bars 1 to 3 win the scroll. **Bar 4 wins the watch time.**

### Before

> Hey guys, so today I want to talk about websites and why they matter for your business.

### After

> **Bar 1** Your business website is losing you phone calls.<br>
> **Bar 2** Every visitor who can't find your number in three seconds is calling your competitor.<br>
> **Bar 3** But the fix isn't a prettier design.<br>
> **Bar 4** It's three boring changes, and the last one is the one nobody does.

### Try it

```
Use four-bar-hook: write 3 hooks for a 45 second Reel about pricing my web design services.
```

```
Use four-bar-hook to score this script and fix the weakest bar: <paste script>
```

### What's inside

| File | What it does |
|---|---|
| `SKILL.md` | The method, workflow, scorecard (1 to 5 per bar), output format, review mode |
| `references/patterns.md` | Templates for every lever, flip and lock, worked examples across niches |
| `scripts/hook_check.py` | Zero-dependency checker: flags warm-up openers, buried topics, missing flips, begging locks and slow hooks |

```bash
python plugins/four-bar-hook/skills/four-bar-hook/scripts/hook_check.py script.txt
```

Guardrails built in: never invents stats or results, and keeps em-dashes out of on-screen copy.

---

## Credit

Bars 1 to 3 build on the **Triple Hook** (Context, Lean, Contrarian Snapback) taught by **Creatorberry**. Go watch their lessons. Bar 4 (Lock It), the four-bar framing, the lever and flip names, the checker and all wording and examples here are original to this project. Not affiliated with or endorsed by Creatorberry.

---

## About

Built by **Mr. CAP** (Cornelius A. Pratt): Houston rapper, author of *The Art of ISM*, original South Park Coalition member and founder of CAPISM AI. Thirty-plus years writing hooks for records. Now writing them for AI.

Every CAPISM skill is made the same way: study a real method, put my own spin on it, use AI to turn it into something agents can run, test it, ship it free.

- Portfolio (design, music, games and tech): [portfolio.mrcap.chatgpt.site](https://portfolio.mrcap.chatgpt.site/)
- Artist site: [mrcap1.com](https://mrcap1.com)
- Star or watch this repo to catch the next drop

## Roadmap

- [x] 4-Bar Hook
- [ ] Next skill drops here first. Open an issue with the method you want turned into a skill.

## Contributing

Issues and pull requests welcome: better examples, new niches, translations, fixes. Keep it practical, and keep em-dashes out of on-screen copy.

## License

[MIT](LICENSE). Use it, fork it, build on it. A link back is appreciated.
