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
  build_folders.py       builds sermons/<date>/ from the Mac's transcripts-sermon/
voiceid.py               identifies the preacher by voice (samples inside each sermon; learns voices from known_preachers.csv)
known_preachers.csv      sermons where the preacher is named in the recording
sermon-index.csv         every sermon: preacher (by voice), sermon start/end in the recording
sources.txt              YouTube link and upload date for each recording
```

Transcripts hold only the preacher's part: the start and end were found by voice
(the stretch where the preacher's voice holds) and set on a sentence from the
transcript. Preachers were matched by voice and named from the recordings.

Folder dates are the Sunday of the service. YouTube's upload date is usually
the Monday after, and both are listed at the top of each report.

## Index

| Date | Title | Preacher | Text |
|---|---|---|---|
| [2026-01-04](sermons/2026-01-04/report.md) | The Christian Economy | Dusty | Ephesians 6:5–9 |
| [2026-01-11](sermons/2026-01-11/report.md) | The Christian War | Todd | Ephesians 6:10–20 |
| [2026-01-18](sermons/2026-01-18/report.md) | News From the Front | Josh | Ephesians 6:21–24 |
| [2026-02-01](sermons/2026-02-01/report.md) | Go Therefore, to Norman and Make Disciples | Dusty | Matthew 28:18–20 |
| [2026-02-08](sermons/2026-02-08/report.md) | Fellowship with the Word of Life | Todd | 1 John 1:1–4 |
| [2026-02-15](sermons/2026-02-15/report.md) | Fellowship in the Light | Pastor Todd | 1 John 1:5–2:2 |
| [2026-02-22](sermons/2026-02-22/report.md) | How Do You Know That You Know Christ? | Dusty | 1 John 2:3–11 |
| [2026-03-01](sermons/2026-03-01/report.md) | Overcoming the World in the Love of Christ | Pastor Todd | 1 John 2:12–17 |
| [2026-03-08](sermons/2026-03-08/report.md) | Antichrist Versus Anointed: The Truth Is Confessed | Todd | 1 John 2:18–27 |
| [2026-03-15](sermons/2026-03-15/report.md) | Children of God or Children of the Devil? | Pastor Dusty | 1 John 2:28–3:10 |
| [2026-03-22](sermons/2026-03-22/report.md) | The Mark of Love: Christ's Life for You | Todd | 1 John 3:11–24 |
| [2026-03-29](sermons/2026-03-29/report.md) | Test the Spirits: Christ or Antichrist in a World of Deception | Todd | 1 John 4:1–6 |
| [2026-04-05](sermons/2026-04-05/report.md) | Loved by God, Loving One Another | Dusty | 1 John 4:7–21 |
| [2026-04-12](sermons/2026-04-12/report.md) | The World Conquering Faith | Todd | 1 John 5:1–12 |
| 2026-04-19 | _(report pending)_ | | |
| 2026-04-26 | _(report pending)_ | | |
| 2026-05-03 | _(report pending)_ | | |
| 2026-05-10 | _(report pending)_ | | |
| 2026-05-17 | _(report pending)_ | | |
| 2026-05-24 | _(report pending)_ | | |
| 2026-05-31 | _(report pending)_ | | |
| 2026-06-07 | _(report pending)_ | | |
| 2026-06-14 | _(report pending)_ | | |
| 2026-06-21 | _(report pending)_ | | |
| 2026-06-28 | _(report pending)_ | | |
| 2026-07-05 | _(report pending)_ | | |
| 2026-07-12 | _(report pending)_ | | |
| 2026-07-19 | _(report pending)_ | | |
| 2026-07-26 | _(report pending)_ | | |
| 2026-08-02 | _(report pending)_ | | |
| 2026-08-09 | _(report pending)_ | | |
| 2026-08-16 | _(report pending)_ | | |
| 2026-08-23 | _(report pending)_ | | |
| 2026-08-30 | _(report pending)_ | | |
| 2026-09-06 | _(report pending)_ | | |
| 2026-09-13 | _(report pending)_ | | |
| 2026-09-20 | _(report pending)_ | | |
| 2026-09-27 | _(report pending)_ | | |
| 2026-10-25 | _(report pending)_ | | |
| 2026-11-08 | _(report pending)_ | | |
| 2026-11-15 | _(report pending)_ | | |
| 2026-11-29 | _(report pending)_ | | |
