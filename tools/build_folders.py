"""Create sermons/<Lord's Day date>/ with transcript.srt and transcript.md.

YouTube's upload date is usually the Monday after the service, so the folder
uses the Sunday on or before it.

    python tools/build_folders.py <grbc folder with sources.txt and transcripts/>
"""
import datetime as dt
import os
import re
import shutil
import subprocess
import sys

src = sys.argv[1]
repo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
links = {}
for line in open(os.path.join(src, "sources.txt"), encoding="utf-8"):
    m = re.search(r"watch\?v=([\w-]{11})", line)
    if m:
        links[m[1]] = line.split("|")[-1].strip()

for f in sorted(os.listdir(os.path.join(src, "transcripts"))):
    m = re.match(r"(\d{4}-\d{2}-\d{2}) - (.*) \[([\w-]{11})\]\.srt$", f)
    if not m:
        continue
    up, title, vid = m[1], m[2], m[3]
    d = dt.date.fromisoformat(up)
    sunday = d - dt.timedelta(days=(d.weekday() + 1) % 7)
    folder = os.path.join(repo, "sermons", sunday.isoformat())
    os.makedirs(folder, exist_ok=True)
    srt = os.path.join(folder, "transcript.srt")
    shutil.copyfile(os.path.join(src, "transcripts", f), srt)
    subprocess.run([sys.executable, os.path.join(repo, "tools", "trim_sermon.py"), folder], check=True)
    url = links.get(vid, f"https://www.youtube.com/watch?v={vid}")
    title = title.replace("？", "?").replace("：", ":")
    md = subprocess.run([sys.executable, os.path.join(repo, "tools", "srt_to_md.py"),
                         srt, title, url], capture_output=True, text=True, check=True).stdout
    open(os.path.join(folder, "transcript.md"), "w", encoding="utf-8").write(md)
    print(sunday, up, vid, title)
