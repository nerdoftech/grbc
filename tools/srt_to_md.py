"""Turn a Whisper .srt into a readable transcript.md.

Groups cues into paragraphs of about a minute, each starting with a [mm:ss]
timestamp, and drops Whisper's repetition loops (the same line repeated
over and over in silent stretches).

    python tools/srt_to_md.py transcript.srt "Title" "https://youtu.be/..." > transcript.md
"""
import re
import sys

srt, title, url = sys.argv[1], sys.argv[2], sys.argv[3]
blocks = re.split(r"\n\s*\n", open(srt, encoding="utf-8").read().strip())
cues = []
for b in blocks:
    lines = b.strip().splitlines()
    if len(lines) < 3:
        continue
    m = re.match(r"(\d+):(\d+):(\d+)", lines[1])
    if not m:
        continue
    t = int(m[1]) * 3600 + int(m[2]) * 60 + int(m[3])
    text = " ".join(lines[2:]).strip()
    if text:
        cues.append((t, text))

# drop repetition loops: a line identical to one of the previous 3 lines
clean, removed = [], 0
for t, text in cues:
    if any(text == p for _, p in clean[-3:]):
        removed += 1
        continue
    clean.append((t, text))


def stamp(t):
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


out = [f"# Transcript: {title}", "",
       f"Source: <{url}>  ", "Machine transcript (Whisper large-v3-turbo); "
       "expect some misheard words and names. Trimmed to the sermon; "
       "the rest of the service is left out.", ""]
para, start = [], None
for t, text in clean:
    if start is None:
        start = t
    para.append(text)
    if t - start >= 60 and text.endswith((".", "?", "!")):
        out += [f"**[{stamp(start)}]** " + " ".join(para), ""]
        para, start = [], None
if para:
    out += [f"**[{stamp(start)}]** " + " ".join(para), ""]
if removed:
    out += [f"_{removed} repeated machine-transcription lines removed._", ""]
sys.stdout.write("\n".join(out))
