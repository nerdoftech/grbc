"""Rebuild the Index table in README.md from each sermons/<date>/report.md."""
import glob
import os
import re

repo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = []
for d in sorted(glob.glob(os.path.join(repo, "sermons", "*"))):
    date = os.path.basename(d)
    rep = os.path.join(d, "report.md")
    if not os.path.exists(rep):
        rows.append(f"| {date} | _(report pending)_ | | |")
        continue
    txt = open(rep, encoding="utf-8").read()
    title = re.search(r"^# (.+)$", txt, re.M)[1]
    field = lambda k: (re.search(rf"\*\*{k}\*\* \| (.+?) \|", txt) or [None, ""])[1]
    preacher = re.sub(r"\s*\(.*?\)", "", field("Preacher"))
    rows.append(f"| [{date}](sermons/{date}/report.md) | {title} | {preacher} | {field('Text')} |")
readme = os.path.join(repo, "README.md")
head = open(readme, encoding="utf-8").read().split("## Index")[0]
table = "## Index\n\n| Date | Title | Preacher | Text |\n|---|---|---|---|\n" + "\n".join(rows) + "\n"
open(readme, "w", encoding="utf-8").write(head + table)
