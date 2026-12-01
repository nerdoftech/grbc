"""Work out who preached each sermon by voice.

Every recording starts with the preacher's opening prayer, so the script takes
minutes 0:30-4:30 of each file in audio/ and turns that voice into a
"voiceprint" (SpeechBrain ECAPA speaker model).

Step 1 - group:  if voices/ is empty, it groups the sermons by voice and
                 writes groups.txt. Listen to one sermon from each group.
Step 2 - name:   copy one sermon per preacher into voices/, named after him,
                 e.g.  cp "audio/2026-01-04 - ... .m4a" "voices/John Smith.m4a"
Step 3 - match:  run again. Every sermon is matched to the closest voice and
                 written to preachers.csv; unsure matches are marked CHECK.

Run from the folder that holds audio/:
    ~/voiceid/bin/python voiceid.py
"""
import csv
import glob
import os
import subprocess
import tempfile

import soundfile as sf
import torch
from scipy.cluster.hierarchy import fcluster, linkage

START, DUR = 30, 240        # seconds: skip the first 30 s, use the next 4 min
GROUP_CUTOFF = 0.6          # cosine distance; lower = more, tighter groups
MIN_SCORE, MIN_GAP = 0.45, 0.08  # below these a match is marked CHECK
CACHE = ".voiceid-cache.pt"

_enc = None


def encoder():
    global _enc
    if _enc is None:
        from speechbrain.inference.speaker import EncoderClassifier
        _enc = EncoderClassifier.from_hparams(
            source="speechbrain/spkrec-ecapa-voxceleb",
            savedir=os.path.expanduser("~/.cache/ecapa-voxceleb"),
        )
    return _enc


def embed(path):
    with tempfile.TemporaryDirectory() as d:
        wav = os.path.join(d, "clip.wav")
        subprocess.run(
            ["ffmpeg", "-v", "error", "-y", "-ss", str(START), "-t", str(DUR),
             "-i", path, "-ac", "1", "-ar", "16000", wav],
            check=True,
        )
        data, _ = sf.read(wav, dtype="float32")
    with torch.no_grad():
        e = encoder().encode_batch(torch.from_numpy(data).unsqueeze(0)).squeeze()
    return torch.nn.functional.normalize(e, dim=0)


def embed_all(files):
    cache = torch.load(CACHE) if os.path.exists(CACHE) else {}
    for i, f in enumerate(files, 1):
        if f not in cache:
            print(f"[{i}/{len(files)}] {os.path.basename(f)}")
            cache[f] = embed(f)
            torch.save(cache, CACHE)
    return {f: cache[f] for f in files}


def group(emb):
    files = list(emb)
    if len(files) < 2:
        raise SystemExit("Need at least two sermons in audio/ to group.")
    X = torch.stack([emb[f] for f in files]).numpy()
    labels = fcluster(linkage(X, "average", metric="cosine"),
                      GROUP_CUTOFF, criterion="distance")
    groups = {}
    for f, g in zip(files, labels):
        groups.setdefault(g, []).append(os.path.basename(f))
    ordered = sorted(groups.values(), key=len, reverse=True)
    with open("groups.txt", "w") as fh:
        for n, members in enumerate(ordered, 1):
            fh.write(f"Group {n} ({len(members)} sermons)\n")
            fh.writelines(f"    {m}\n" for m in sorted(members))
            fh.write("\n")
    print(open("groups.txt").read())
    print(f"{len(ordered)} groups written to groups.txt. Listen to one sermon "
          "per group, copy it into voices/ named after the preacher, and run "
          "this again.")


def match(emb, voices):
    rows = []
    for f, e in emb.items():
        scores = sorted(((float(e @ v), n) for n, v in voices.items()),
                        reverse=True)
        best, name = scores[0]
        gap = best - scores[1][0] if len(scores) > 1 else best
        flag = "" if best >= MIN_SCORE and gap >= MIN_GAP else "CHECK"
        base = os.path.basename(f)
        print(f"{name:22s} {best:.2f} {flag:5s} {base}")
        rows.append([base[:10], name, f"{best:.2f}", flag, base])
    with open("preachers.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["date", "preacher", "score", "flag", "file"])
        w.writerows(rows)
    print(f"\nWrote preachers.csv ({len(rows)} sermons, "
          f"{sum(1 for r in rows if r[3])} marked CHECK)")


def main():
    files = sorted(glob.glob("audio/*.m4a"))
    if not files:
        raise SystemExit("No .m4a files in audio/.")
    emb = embed_all(files)
    voice_files = sorted(glob.glob("voices/*"))
    if not voice_files:
        group(emb)
        return
    voices = {}
    for f in voice_files:
        name = os.path.splitext(os.path.basename(f))[0]
        # a copied sermon has the same voiceprint as the original in audio/
        voices[name] = embed_all([f])[f]
    match(emb, voices)


if __name__ == "__main__":
    main()
