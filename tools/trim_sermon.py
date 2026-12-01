"""Cut a sermon folder's transcript.srt down to the sermon alone.

Streams can open with another man praying for the preacher (or, in older
streams, music and announcements) and run on into the offering, Lord's
Supper and dismissal. Eric wants only the preacher's part, so
tools/sermon_cuts.tsv lists, per date, a start phrase (text before it is
cut) and an end phrase (it and everything after are cut), both regexes.
Cues are shortened where a phrase falls inside one. Timestamps are
unchanged, so they still line up with the video.

    python tools/trim_sermon.py sermons/2026-04-12
Exits 0 with a message if the folder has no cut listed or the phrase isn't found.
"""
import os
import re
import sys

folder = sys.argv[1].rstrip("/")
date = os.path.basename(folder)
repo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cuts = {}
for line in open(os.path.join(repo, "tools", "sermon_cuts.tsv"), encoding="utf-8"):
    if line.strip() and not line.startswith("#"):
        d, start, end = (line.rstrip("\n").split("\t") + ["", ""])[:3]
        cuts[d] = (start, end)
if date not in cuts:
    print(f"{date}: no cut listed, left as is")
    sys.exit(0)

path = os.path.join(folder, "transcript.srt")
blocks = re.split(r"\n\s*\n", open(path, encoding="utf-8").read().strip())
cues = []
for b in blocks:
    lines = b.strip().splitlines()
    if len(lines) >= 3:
        cues.append((lines[1], " ".join(lines[2:])))

text, offs = "", []
for _, t in cues:
    offs.append(len(text))
    text += t + " "
def find(phrase, pos=0):
    if not phrase:
        return None
    m = re.compile(phrase, re.I | re.S).search(text, pos)
    if not m:
        print(f"{date}: phrase not found, nothing cut: {phrase}")
        sys.exit(0)
    return m


start, end = cuts[date]
a = find(start)
b = find(end, a.end() if a else 0)
lo = a.start() if a else 0
hi = b.start() if b else len(text)

keep = []
for (ts, t), o in zip(cues, offs):
    s0, s1 = max(lo, o), min(hi, o + len(t))
    if s1 > s0 and text[s0:s1].strip():
        keep.append((ts, text[s0:s1].strip()))
out = "\n\n".join(f"{i}\n{ts}\n{t}" for i, (ts, t) in enumerate(keep, 1)) + "\n"
open(path, "w", encoding="utf-8").write(out)
print(f"{date}: kept {keep[0][0][:8]} to {keep[-1][0].split(' --> ')[1][:8]} ({len(cues) - len(keep)} cues dropped)")
