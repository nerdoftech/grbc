"""Cut a sermon folder's transcript.srt where the sermon ends.

The streams run on into the offering, Lord's Supper and dismissal. Eric wants
the transcripts to hold only the sermon, so each folder's cut point is listed
in tools/sermon_cuts.tsv as a phrase (regex) that begins the next part of the
service. Cues from that phrase on are dropped; the cue it falls inside is
shortened. Timestamps are unchanged, so they still line up with the video.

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
        d, phrase = line.rstrip("\n").split("\t", 1)
        cuts[d] = phrase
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
m = None
for mm in re.finditer(cuts[date], text, re.I | re.S):
    m = mm
    break
if not m:
    print(f"{date}: phrase not found, left as is")
    sys.exit(0)

keep = []
for (ts, t), o in zip(cues, offs):
    if o >= m.start():
        break
    if o + len(t) > m.start():
        t = t[: m.start() - o].strip()
    if t:
        keep.append((ts, t))
out = "\n\n".join(f"{i}\n{ts}\n{t}" for i, (ts, t) in enumerate(keep, 1)) + "\n"
open(path, "w", encoding="utf-8").write(out)
print(f"{date}: cut at {keep[-1][0].split(' --> ')[1][:8]} ({len(cues) - len(keep)} cues dropped)")
