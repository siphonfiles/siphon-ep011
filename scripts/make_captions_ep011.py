"""English captions (SRT) for ep. 011, from the exact voice timeline + the spoken lines turned back into
written form (digits, names, tickers). Timing: graphics/motion/ep011_full.timeline.json (voice events).
Usage: python3 scripts/make_captions_ep011.py  ->  episodes/publish/011-captions-en.srt
"""
import json
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
R = [("about nine billion dollars", "about $9 billion"), ("about three hundred tests", "about 300 tests"),
     ("just twelve ever", "just 12 ever"), ("the thirteenth of December, twenty twenty-six", "13 December 2026"),
     ("Two thousand and three.", "2003."), ("is nineteen,", "is 19,"),
     ("about nine hundred and forty-five million dollars", "about $945 million"), ("By twenty fourteen", "By 2014"),
     ("only twelve of them", "only 12 of them"), ("December twenty thirteen", "December 2013"),
     ("In twenty twelve and twenty thirteen", "In 2012 and 2013"),
     ("fifty-seven million dollars, then ninety-two million", "$57 million, then $92 million"),
     ("late twenty thirteen", "late 2013"), ("fifteen million dollars left", "$15 million left"),
     ("up to two million a week", "up to $2 million a week"),
     ("for twenty fifteen, of two hundred and thirty million dollars", "for 2015, of $230 million"),
     ("two hundred million dollars in revenue", "$200 million in revenue"),
     ("for twenty fifteen?", "for 2015?"), ("about one point nine million dollars", "about $1.9 million"),
     ("two hundred and thirty million", "$230 million"), ("under two million", "under $2 million"),
     ("ran twelve tests", "ran 12 tests"), ("In twenty fifteen", "In 2015"),
     ("March twenty eighteen", "March 2018"), ("the S-E-C", "the SEC"),
     ("seven hundred million dollars", "$700 million"), ("five hundred thousand dollar penalty", "$500,000 penalty"),
     ("January, twenty twenty-two", "January 2022"), ("four counts", "four counts"),
     ("four hundred and fifty-two million dollars", "$452 million"), ("twelve investors", "12 investors"),
     ("About fifty-four million", "About $54 million"), ("almost thirteen years", "almost 13 years"),
     ("In twenty twenty-five", "In 2025"), ("Thirty-four days", "34 days"),
     ("The twelve tests", "The 12 tests"), ("Theranos two point oh", "Theranos 2.0"),
     ("February, twenty thirty", "February 2030"), ("August, twenty twenty-seven", "August 2027"),
     ("Glaxo-Smith-Kline", "GlaxoSmithKline"), ("Sunny Bal-wani", "Sunny Balwani")]
TEXT = {}
for d in json.load(open(os.path.join(ROOT, "sound/ep011/ep011_lines.json"))):
    t = d["text"]
    for a, b in R:
        t = t.replace(a, b)
    TEXT[d["id"]] = t
TL = json.load(open(os.path.join(ROOT, "graphics/motion/ep011_full.timeline.json")))
OUT = os.path.join(ROOT, "episodes/publish/011-captions-en.srt")
MAX = 84


def _balanced(p):
    """Split a long sentence into the fewest pieces <= MAX, cutting at commas/colons when close to the
    balanced point, otherwise at a space; no short widows."""
    words = p.split(" ")
    k = -(-len(p) // MAX)
    while True:
        target = len(p) / k
        out, cur = [], ""
        for w in words:
            cand = (cur + " " + w).strip()
            if cur and len(cand) > target + 12 and len(out) < k - 1:
                out.append(cur)
                cur = w
            elif cur and cur.endswith((",", ":", ";")) and len(cur) >= target * 0.7 and len(out) < k - 1:
                out.append(cur)
                cur = w
            else:
                cur = cand
        out.append(cur)
        if all(len(x) <= MAX for x in out):
            return out
        k += 1


def chunks(text):
    parts = re.split(r"(?<=[.!?\"])\s+(?=[A-Z\"])", text.strip())
    out = []
    for p in parts:
        out += _balanced(p) if len(p) > MAX else [p]
    merged = []
    for c in out:
        if merged and len(merged[-1]) + 1 + len(c) <= MAX and (len(c) < 30 or len(merged[-1]) < 30):
            merged[-1] = merged[-1] + " " + c
        else:
            merged.append(c)
    return merged


def ts(t):
    t = max(0.0, t)
    h, r = divmod(int(round(t * 1000)), 3600000)
    m, r = divmod(r, 60000)
    s, ms = divmod(r, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main():
    voices = [e for e in TL["events"] if e["kind"] == "voice"]
    cues = []
    for e in voices:
        text = TEXT[e["id"]]
        cs = chunks(text)
        total = sum(len(c) for c in cs)
        t = e["t"]
        for c in cs:
            d = e["dur"] * len(c) / total
            cues.append((t, t + d, c))
            t += d
    # no overlaps, small gap
    fixed = []
    for i, (a, b, c) in enumerate(cues):
        if i + 1 < len(cues):
            b = min(b, cues[i + 1][0] - 0.04)
        fixed.append((a, max(b, a + 0.6), c))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        for i, (a, b, c) in enumerate(fixed, 1):
            f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{c}\n\n")
    print(len(fixed), "cues ->", OUT)


if __name__ == "__main__":
    main()
