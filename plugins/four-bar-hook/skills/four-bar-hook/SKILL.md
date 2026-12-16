---
name: four-bar-hook
description: Write, score and fix short-form video hooks with the 4-Bar Hook (Name It, Bait It, Flip It, Lock It). Use for TikTok, Reels, Shorts or YouTube intros, ad openers, or when asked to write, rewrite or review a hook or video script. Not for long-form articles or video editing.
---

# The 4-Bar Hook

In music, the hook is the part people can't get out of their head, and it is often four bars. A video hook works the same way: four tight lines that grab the viewer, pull them in, flip the script and lock them in for the rest.

| Bar | Move | Job |
|---|---|---|
| 1 | **Name It** | Say what this is about in the first few words |
| 2 | **Bait It** | Give a specific reason to want the next line |
| 3 | **Flip It** | Flip what they expect, like flipping a sample |
| 4 | **Lock It** | Map the payoff and save the best for last, so they stay to the end |

All four bars land in roughly the first 10 to 15 seconds. Bars 1 to 3 win the scroll. Bar 4 wins the watch time.

Credit: Bars 1 to 3 adapt the Triple Hook (Context, Lean, Contrarian Snapback) taught by Creatorberry. Bar 4, the bar framing and the lever names are the CAPISM spin by Mr. CAP.

## Bar 1: Name It

Viewers stay for content they have a stake in. Bar 1 tells them instantly whether this video is for them.

- The topic lands in the **first 3 to 5 words**, never in the back half of the sentence.
- No warm-up: cut "Hey guys", "So today", "I want to talk about", "Okay so".
- **Say it, show it, write it.** The topic is spoken, on screen and in the on-screen text at the same moment. When writing a script, give the on-screen text and a visual note for Bar 1.
- Use the viewer's words and name something specific (a tool, result, place, number).

## Bar 2: Bait It

Bar 1 buys a second. Bar 2 makes them want the next line, and pulls their curiosity in a specific direction.

Pick a lever:
- **Receipts**: real proof or a real number that backs the claim. Only use numbers the user gives you. Never invent a stat, result or quote.
- **Pain or Gain**: a specific pain they feel or a result they want.
- **Plot Twist**: something unexpected that clashes with what they believe.

**Read-back test (mandatory):** read Bars 1 and 2 on their own. Is the topic clear? Is there a pull to lean in? If either is "kind of", rewrite.

## Bar 3: Flip It

Producers take a sample everybody knows and flip it into something nobody saw coming. After Bar 2 the viewer is leaning toward an answer. Bar 3 flips it: something true that turns them down another path. The surprise resets attention and commits them.

Flips:
- **Not That**: rule out the obvious answer. "But the fix isn't a prettier design."
- **Reverse**: the intuitive move is the wrong one. "Posting every day is why your reach dropped."
- **The 1%**: "Everyone does X. The ones who win do Y."
- **Wrong Problem**: "That's not your real problem. This is."
- **Backfire**: "It worked. That was the problem."

Rules: it must reverse the direction Bar 2 created (continuing the thought is not a flip), it must be true, the body must pay it off, and it fits in one short line. Common openers: *but, except, actually, the problem is, turns out*.

## Bar 4: Lock It

The first three bars stop the scroll. Bar 4 keeps them through the body. One line that tells them exactly what they get for staying, and hints that the best part comes last.

Locks:
- **Map Lock**: the count and the cost. "Three boring changes. One afternoon."
- **Last Bar Lock**: the best one is at the end. "And number three is the one nobody does."
- **Stakes Lock**: what it costs to leave. "Skip one and the other two don't work."

Rules:
- Be specific: a number, a time, a result. "Stay to the end" or "you won't believe the last one" is begging, not locking.
- Keep the promise. Whatever Bar 4 maps, the body delivers, in that order, with the strongest item last.
- Bar 4 often merges with Bar 3 in one breath ("But the fix isn't a redesign. It's three boring changes, and the last one is the one nobody does."). That's fine as long as both jobs get done.

## Flow (the rhythm check)

Read the four bars like lyrics. Each bar is one line, ideally 6 to 14 words. If a bar runs long or trips your tongue, cut words. Short beats long. Vary the line lengths so it doesn't sound like a list.

## Workflow

1. **Gather** (ask only for what is missing): topic, audience, the one takeaway, real proof (numbers, results), CTA, platform and target length.
2. **Draft 3 to 5 hook options.** For each: the four bars, the lever (Bar 2), the flip (Bar 3), the lock (Bar 4), on-screen text for Bar 1, and a score. Recommend one and say why.
3. **Write the body** once the user picks: deliver what Bar 4 mapped, in order, best item last. Then a one-line recap and one CTA. Spoken pace is about 170 to 180 words a minute: 30 s is about 90 words, 60 s about 180.
4. **Check** with the scorecard and read-back test. If the script is in a file, run `python scripts/hook_check.py <file>` (or pipe text in) for an automatic first pass. Fix anything under 4 before delivering.
5. **Review mode**: given an existing hook or script, score each bar, quote the weakest line, and give 2 or 3 rewrites that fix it.

## Scorecard (1 to 5 each)

| Bar | 5 | 1 |
|---|---|---|
| Name It | Topic in first 3 to 5 words, specific, viewer's language | Late, vague, behind a greeting |
| Bait It | Specific lever, clear direction of curiosity | Generic ("you won't believe this") |
| Flip It | Clearly reverses the expected direction, true, paid off | Missing, or just the next step |
| Lock It | Specific map or stakes, best item saved for last, delivered | Missing, vague, or begging |
| Flow | Four tight bars inside 15 s, reads like a line of lyrics | Rambling, hook runs past 20 s |

## Output format

```
OPTION 1  [Bait: Pain | Flip: Not That | Lock: Last Bar]  Score: N5 B4 F5 L5 Flow 5
On screen: "YOUR SITE IS LOSING CALLS"
Bar 1: Your business website is losing you phone calls.
Bar 2: Every visitor who can't find your number in three seconds is calling your competitor.
Bar 3: But the fix isn't a prettier design.
Bar 4: It's three boring changes, and the last one is the one nobody does.
```

For full scripts, label sections HOOK (Bars 1 to 4) / BODY / RECAP / CTA and give an estimated runtime.

## Style rules

- Short spoken lines. Read it out loud in your head.
- Never use em-dashes in hooks, scripts or on-screen text. Use commas, periods or colons.
- No fabricated proof. No numbers? Use Pain or Gain, or Plot Twist.

## Files

- `references/patterns.md`: templates for every lever, flip and lock, worked examples across niches, common mistakes
- `scripts/hook_check.py`: zero-dependency checker (read-back, warm-ups, buried topic, missing flip or lock, begging locks, em-dashes, timing)
