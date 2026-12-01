# GRBC sermons

Sermons from Grace Reformed Baptist Church (Elgin), taken from the church's
YouTube channel, <https://www.youtube.com/@grbcelgin>, transcribed with Whisper
and written up as study reports.

## Layout

```
sermons/
  2026-01-04/            the Lord's Day the sermon was preached
    report.md            summary, outline, applications, sources, Scripture table
    transcript.md        readable transcript with [mm:ss] timestamps (sermon only)
    transcript.srt       Whisper subtitles, trimmed to the sermon
tools/
  srt_to_md.py           .srt -> transcript.md (drops Whisper repetition loops)
  build_folders.py       builds sermons/<date>/ from the Mac's transcripts/
  trim_sermon.py         trims a transcript to the preacher alone (opening prayer by others, music, offering, Supper dropped)
  sermon_cuts.tsv        per-date start and end phrases for the trim
voiceid.py               identifies the preacher by voice (samples inside each sermon; learns voices from known_preachers.csv)
known_preachers.csv      sermons where the preacher is named in the recording
```

Folder dates are the Sunday of the service. YouTube's upload date is usually
the Monday after, and both are listed at the top of each report.

## Index

| Date | Title | Preacher | Text |
|---|---|---|---|
| [2026-01-04](sermons/2026-01-04/report.md) | The Christian Economy | Dusty | Ephesians 6:5–9 |
| [2026-01-11](sermons/2026-01-11/report.md) | The Christian War | Todd | Ephesians 6:10–20 |
| [2026-01-18](sermons/2026-01-18/report.md) | News From the Front | Josh | Ephesians 6:21–24 |
| [2026-02-01](sermons/2026-02-01/report.md) | Go Therefore, to Norman and Make Disciples | Not named in the recording | Matthew 28:18–20 |
| [2026-02-08](sermons/2026-02-08/report.md) | Fellowship with the Word of Life | Todd | 1 John 1:1–4 |
| [2026-02-15](sermons/2026-02-15/report.md) | Fellowship in the Light | Pastor Todd | 1 John 1:5–2:2 |
| [2026-02-22](sermons/2026-02-22/report.md) | How Do You Know That You Know Christ? | Dusty | 1 John 2:3–11 |
| [2026-03-01](sermons/2026-03-01/report.md) | Overcoming the World in the Love of Christ | Pastor Todd | 1 John 2:12–17 |
| [2026-03-08](sermons/2026-03-08/report.md) | Antichrist Versus Anointed: The Truth Is Confessed | Todd | 1 John 2:18–27 |
| [2026-03-15](sermons/2026-03-15/report.md) | Children of God or Children of the Devil? | Pastor Dusty | 1 John 2:28–3:10 |
| [2026-03-22](sermons/2026-03-22/report.md) | The Mark of Love: Christ's Life for You | Not named. Likely Todd | 1 John 3:11–24 |
| [2026-03-29](sermons/2026-03-29/report.md) | Test the Spirits: Christ or Antichrist in a World of Deception | Todd | 1 John 4:1–6 |
| [2026-04-05](sermons/2026-04-05/report.md) | Loved by God, Loving One Another | Dusty | 1 John 4:7–21 |
| [2026-04-12](sermons/2026-04-12/report.md) | The World Conquering Faith | Todd | 1 John 5:1–12 |
