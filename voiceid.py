"""Work out who preached each sermon by voice.

For every file in audio/ the script takes several one-minute samples from
inside the sermon itself, so the voiceprint is the preacher's and not the man
who prays for him first. The sermon's span comes from its trimmed transcript
in transcripts-sermon/ (first and last subtitle). If there is none, it falls
back to the full transcript in transcripts/, skipping the first 2 minutes and
the last 30% (offering, Supper). Each sample becomes a voiceprint (SpeechBrain
ECAPA speaker model) and the samples are averaged.

Known preachers come from known_preachers.csv (video_id,name): sermons where
the preacher is named in the recording. Their voiceprints are averaged into
one per preacher, and every sermon is matched to the closest one. Sermons
whose voice doesn't clearly match anyone are marked CHECK, and the unknown
ones are also grouped by voice in groups.txt so a new preacher stands out.

Output: preachers.csv (date, video_id, preacher, score, flag, named_as, file).
A "named_as" that disagrees with the voice match is flagged MISMATCH.

Run from the folder that holds audio/:
    ~/voiceid/bin/python voiceid.py
"""
import csv
import glob
import os
import re
import subprocess
import tempfile

import soundfile as sf
import torch
from scipy.cluster.hierarchy import fcluster, linkage

SAMPLES, SAMPLE_LEN = 5, 60      # five one-minute samples per sermon
GROUP_CUTOFF = 0.5               # cosine distance for grouping unknown voices
MIN_SCORE, MIN_GAP = 0.45, 0.08  # below these a match is marked CHECK
CACHE = ".voiceid-cache-v2.pt"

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


def vid(path):
    m = re.search(r"\[([\w-]{11})\]", os.path.basename(path))
    return m[1] if m else os.path.basename(path)


def srt_span(path):
    times = re.findall(r"(\d+):(\d+):(\d+),\d+ --> (\d+):(\d+):(\d+)",
                       open(path, encoding="utf-8").read())
    if not times:
        return None
    a, b = times[0], times[-1]
    return (int(a[0]) * 3600 + int(a[1]) * 60 + int(a[2]),
            int(b[3]) * 3600 + int(b[4]) * 60 + int(b[5]))


def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def sermon_span(audio):
    base = os.path.splitext(os.path.basename(audio))[0]
    trimmed = f"transcripts-sermon/{base}.srt"
    if os.path.exists(trimmed) and (s := srt_span(trimmed)):
        return s, "trimmed transcript"
    full = f"transcripts/{base}.srt"
    end = srt_span(full)[1] if os.path.exists(full) and srt_span(full) else duration(audio)
    return (120, int(end * 0.7)), "estimate"


def embed(path, span):
    start, end = span
    usable = end - start - SAMPLE_LEN
    if usable < SAMPLE_LEN:          # very short recording: one sample
        offsets = [max(0, start)]
    else:
        offsets = [start + usable * (i + 0.5) / SAMPLES for i in range(SAMPLES)]
    vecs = []
    with tempfile.TemporaryDirectory() as d:
        for n, off in enumerate(offsets):
            wav = os.path.join(d, f"{n}.wav")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(int(off)),
                            "-t", str(SAMPLE_LEN), "-i", path, "-ac", "1",
                            "-ar", "16000", wav], check=True)
            data, _ = sf.read(wav, dtype="float32")
            if len(data) < 16000 * 5:
                continue
            with torch.no_grad():
                e = encoder().encode_batch(torch.from_numpy(data).unsqueeze(0)).squeeze()
            vecs.append(torch.nn.functional.normalize(e, dim=0))
    if not vecs:
        return None
    return torch.nn.functional.normalize(torch.stack(vecs).mean(0), dim=0)


def embed_all(files):
    cache = torch.load(CACHE) if os.path.exists(CACHE) else {}
    out = {}
    for i, f in enumerate(files, 1):
        span, how = sermon_span(f)
        key = f"{f}|{span[0]}|{span[1]}"
        if key not in cache:
            print(f"[{i}/{len(files)}] {os.path.basename(f)}  "
                  f"sermon {span[0]//60}:{span[0]%60:02d}-{span[1]//60}:{span[1]%60:02d} ({how})")
            cache[key] = embed(f, span)
            torch.save(cache, CACHE)
        if cache[key] is not None:
            out[f] = cache[key]
        else:
            print(f"   skipped (too little audio): {os.path.basename(f)}")
    return out


def load_known():
    known = {}
    if os.path.exists("known_preachers.csv"):
        for row in csv.DictReader(open("known_preachers.csv")):
            known[row["video_id"].strip()] = row["name"].strip()
    return known


def group_unknown(emb, files):
    with open("groups.txt", "w") as fh:
        if len(files) < 2:
            fh.write("Fewer than two unmatched sermons; nothing to group.\n")
            return
        X = torch.stack([emb[f] for f in files]).numpy()
        labels = fcluster(linkage(X, "average", metric="cosine"),
                          GROUP_CUTOFF, criterion="distance")
        groups = {}
        for f, g in zip(files, labels):
            groups.setdefault(g, []).append(os.path.basename(f))
        for n, members in enumerate(sorted(groups.values(), key=len, reverse=True), 1):
            fh.write(f"Voice group {n} ({len(members)} sermons)\n")
            fh.writelines(f"    {m}\n" for m in sorted(members))
            fh.write("\n")


def main():
    files = sorted(glob.glob("audio/*.m4a"))
    if not files:
        raise SystemExit("No .m4a files in audio/.")
    emb = embed_all(files)
    known = load_known()

    prints = {}
    for f, e in emb.items():
        if vid(f) in known:
            prints.setdefault(known[vid(f)], []).append(e)
    if not prints:
        raise SystemExit("known_preachers.csv names no sermon found in audio/.")
    voices = {n: torch.nn.functional.normalize(torch.stack(v).mean(0), dim=0)
              for n, v in prints.items()}
    print("\nVoiceprints from named sermons: " +
          ", ".join(f"{n} ({len(v)})" for n, v in prints.items()) + "\n")

    rows, unsure = [], []
    for f, e in emb.items():
        scores = sorted(((float(e @ v), n) for n, v in voices.items()), reverse=True)
        best, name = scores[0]
        gap = best - scores[1][0] if len(scores) > 1 else best
        flag = "" if best >= MIN_SCORE and gap >= MIN_GAP else "CHECK"
        named = known.get(vid(f), "")
        if named and named != name:
            flag = "MISMATCH"
        if flag:
            unsure.append(f)
        base = os.path.basename(f)
        print(f"{name:10s} {best:.2f} {gap:.2f} {flag:8s} {base}")
        rows.append([base[:10], vid(f), name, f"{best:.2f}", flag, named, base])
    with open("preachers.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["upload_date", "video_id", "preacher", "score", "flag",
                    "named_as", "file"])
        w.writerows(rows)
    group_unknown(emb, unsure)
    print(f"\nWrote preachers.csv ({len(rows)} sermons, {len(unsure)} flagged). "
          "Flagged sermons are grouped by voice in groups.txt.")


if __name__ == "__main__":
    main()
