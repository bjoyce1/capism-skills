#!/usr/bin/env python3
"""4-Bar Hook checker. Standard library only.

Usage:
  python hook_check.py script.txt
  echo "Your hook text..." | python hook_check.py
  python hook_check.py script.txt --json

Treats the first four sentences as Bars 1 to 4, prints the read-back, and
flags common problems. A first pass only: the agent still scores each bar.
"""
import json
import re
import sys

WARMUPS = [
    "hey guys", "hey everyone", "hi guys", "what's up", "whats up", "so today", "today i", "today we",
    "in this video", "i want to talk", "let me tell you", "okay so", "ok so", "so i", "welcome back",
    "before we start", "real quick", "quick story", "let's talk about", "lets talk about",
]
FLIP_SIGNALS = [
    "but", "except", "here's the thing", "heres the thing", "the problem is", "actually", "turns out",
    "the opposite", "instead", "isn't", "is not", "wasn't", "never", "wrong", "that was the problem",
]
LOCK_SIGNALS = [
    "number", "the last", "the third", "the second", "the one", "nobody", "most people", "by the end",
    "skip", "miss", "steps", "changes", "moves", "things", "ways", "rules", "minutes", "afternoon",
    "one", "two", "three", "four", "five",
]
BEGGING = ["stay to the end", "watch till the end", "watch until the end", "stay till the end",
           "you won't believe", "stick around", "stay with me", "wait for it"]
FILLER = {"so", "um", "uh", "like", "okay", "ok", "well", "now", "hey", "guys", "and", "just", "basically", "literally"}


def sentences(text):
    return [p.strip() for p in re.split(r"(?<=[.!?])\s+", text.strip()) if p.strip()]


def has_any(text, words):
    return [w for w in words if re.search(r"\b" + re.escape(w) + r"\b", text)]


def check(text):
    text = re.sub(r"\s+", " ", text).strip()
    s = sentences(text)
    bars = (s + ["", "", "", ""])[:4]
    words = text.split()
    issues, notes = [], []

    b1 = bars[0].lower()
    for w in WARMUPS:
        if b1.startswith(w):
            issues.append(f"Bar 1 opens with warm-up '{w}'. Lead with the topic.")
            break
    fw = [re.sub(r"[^a-z']", "", w.lower()) for w in bars[0].split()]
    lead = 0
    for w in fw:
        if w in FILLER:
            lead += 1
        else:
            break
    if lead >= 2:
        issues.append(f"Bar 1 starts with {lead} filler words before any content.")
    if len(fw) > 16:
        issues.append(f"Bar 1 is {len(fw)} words. The topic risks landing late; aim for under 14.")

    flip = has_any(" ".join(bars[1:4]).lower(), FLIP_SIGNALS)
    if not flip:
        issues.append("No flip signal in Bars 2 to 4 (but, except, actually, the problem is...). Check Bar 3 reverses the direction.")
    else:
        notes.append("Flip signal(s): " + ", ".join(flip[:4]))

    lock_zone = " ".join(s[2:5]).lower()
    lock = has_any(lock_zone, LOCK_SIGNALS) or re.findall(r"\b\d+\b", lock_zone)
    if not lock:
        issues.append("No Lock found in Bars 3 to 5. Add a line that maps the payoff (a count, a time, the best one last).")
    else:
        notes.append("Lock signal(s): " + ", ".join(str(x) for x in list(lock)[:4]))

    beg = has_any(text.lower(), BEGGING)
    if beg:
        issues.append(f"Begging, not locking: '{beg[0]}'. Name the specific payoff instead.")

    for i, b in enumerate(bars[1:], 2):
        n = len(b.split())
        if n > 18:
            issues.append(f"Bar {i} is {n} words. Read it like a lyric and cut to 14 or fewer.")

    if re.search(r"\d", " ".join(bars[:2])):
        notes.append("Bars 1-2 contain a number. Confirm it is real data from the user.")
    if "\u2014" in text:
        issues.append(f"Contains {text.count(chr(0x2014))} em-dash(es). Replace with commas, periods or colons.")

    hook_secs = len(" ".join(bars).split()) / 175 * 60
    if hook_secs > 16:
        issues.append(f"The four bars take about {hook_secs:.0f}s to say. Tighten to land inside ~15s.")

    return {
        "bars": bars,
        "read_back": " ".join(bars[:2]),
        "hook_seconds": round(hook_secs, 1),
        "total_words": len(words),
        "est_seconds": round(len(words) / 175 * 60, 1),
        "issues": issues,
        "notes": notes,
    }


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    text = open(args[0], encoding="utf-8").read() if args else sys.stdin.read()
    r = check(text)
    if "--json" in sys.argv:
        print(json.dumps(r, indent=2))
        return
    for i, b in enumerate(r["bars"], 1):
        print(f"Bar {i}: {b or '(missing)'}")
    print(f"\nRead-back (Bars 1-2 alone): {r['read_back']}")
    print(f"Hook: ~{r['hook_seconds']}s | Whole script: {r['total_words']} words, ~{r['est_seconds']}s at 175 wpm\n")
    for i in r["issues"]:
        print("ISSUE: " + i)
    for n in r["notes"]:
        print("note:  " + n)
    if not r["issues"]:
        print("No automatic issues found. Still score each bar with the scorecard.")


if __name__ == "__main__":
    main()
