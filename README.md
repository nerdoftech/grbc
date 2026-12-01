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
| [2026-03-01](sermons/2026-03-01/report.md) | Overcoming the World in the Love of Christ | Todd | 1 John 2:12–17 |
| [2026-03-08](sermons/2026-03-08/report.md) | Antichrist Versus Anointed: The Truth Is Confessed | Todd | 1 John 2:18–27 |
| [2026-03-15](sermons/2026-03-15/report.md) | Children of God or Children of the Devil? | Dusty | 1 John 2:28–3:10 |
| [2026-03-22](sermons/2026-03-22/report.md) | The Mark of Love: Christ's Life for You | Todd | 1 John 3:11–24 |
| [2026-03-29](sermons/2026-03-29/report.md) | Test the Spirits: Christ or Antichrist in a World of Deception | Todd | 1 John 4:1–6 |
| [2026-04-05](sermons/2026-04-05/report.md) | Loved by God, Loving One Another | Dusty | 1 John 4:7–21 |
| [2026-04-12](sermons/2026-04-12/report.md) | The World Conquering Faith | Todd | 1 John 5:1–12 |
| [2026-04-19](sermons/2026-04-19/report.md) | Assurance in Prayer and the Right Handling of Sin | Todd | 1 John 5:13–17 |
| [2026-04-26](sermons/2026-04-26/report.md) | Christ Keeps You, Reveals the Truth and Guards You from Idols | Dusty | 1 John 5:18–21 |
| [2026-05-03](sermons/2026-05-03/report.md) | Truth, Love, and the Guarding of Christ | Todd | 2 John 1–7 |
| [2026-05-10](sermons/2026-05-10/report.md) | Guard Your Joy in Christ | Dusty | 2 John 7–13 (a brief return to v. 7, with the bulk on vv. 8–13) |
| [2026-05-17](sermons/2026-05-17/report.md) | Walking in Truth and Loving in Deed | Todd | 3 John 1–8 |
| [2026-05-24](sermons/2026-05-24/report.md) | Numbered Days and Established Work | Dusty | Psalm 90 |
| [2026-05-31](sermons/2026-05-31/report.md) | Which Way, Saints: Diotrephes or Demetrius? | Dusty | 3 John 9–15 |
| [2026-06-07](sermons/2026-06-07/report.md) | The Penitent's Plea | Todd | Psalm 51 |
| [2026-06-14](sermons/2026-06-14/report.md) | The Uprooted Boaster and the Flourishing Olive Tree | Todd | Psalm 52 (with 1 Samuel 21–22) |
| [2026-06-21](sermons/2026-06-21/report.md) | The Fool Says in His Heart, There Is No God | Dusty | Psalm 53 |
| [2026-06-28](sermons/2026-06-28/report.md) | When the Name of God Is All | Todd | Psalm 54 (with 1 Samuel 23) |
| [2026-07-05](sermons/2026-07-05/report.md) | America 250: Kiss the Son | Dusty | Acts 17:24–31 (YouTube title "Acts 17:23–31"; v. 16 also discussed) |
| [2026-07-12](sermons/2026-07-12/report.md) | Cast Your Burden on Yahweh | Todd | Psalm 55 (with 2 Samuel 15–17) |
| [2026-07-19](sermons/2026-07-19/report.md) | What to Do When Obedience Becomes Fearful | Dusty | Psalm 56 (with 1 Samuel 21:10–15) |
| [2026-07-26](sermons/2026-07-26/report.md) | How to Trust God When Enemies Surround You | Dusty | Psalm 57 (with 1 Samuel 22 and 24) |
| [2026-08-02](sermons/2026-08-02/report.md) | The Crushing of God's Judgment | Todd | Psalm 58 (with Psalm 109 and 1 Samuel 26:9) |
| [2026-08-09](sermons/2026-08-09/report.md) | The Key Called Promise | Shane | Psalm 59 (with 1 Samuel 19:11) |
| [2026-08-16](sermons/2026-08-16/report.md) | Under the Banner of Christ the Foe Is Defeated | Matt | Psalm 60 (with 2 Samuel 8; 1 Chronicles 18) |
| [2026-08-23](sermons/2026-08-23/report.md) | Was It for Me? Worship That Delights in God | Dusty | Zechariah 7:4–10; 8:18–19 |
| [2026-08-30](sermons/2026-08-30/report.md) | Jesus in the Storm | Dusty | Mark 4:35–5:1 |
| [2026-09-06](sermons/2026-09-06/report.md) | Love Truth and Peace: The Inner Life of the Worshiping Family | Todd | Zechariah 8:14–19 |
| [2026-09-13](sermons/2026-09-13/report.md) | We Have Heard That God Is with You: The Nations Seek the Lord | Todd | Zechariah 8:20–23 |
| [2026-09-20](sermons/2026-09-20/report.md) | The Word Who Made Us Came to Make Us His (John 1:1–13) | Dusty | John 1:1–18 read; vv. 1–13 preached |
| [2026-09-27](sermons/2026-09-27/report.md) | Your Maker Has Come | Dusty | John 1:14–18 |
| [2026-10-25](sermons/2026-10-25/report.md) | When the Wine Runs Out | Shane | John 2:1–11 |
| [2026-11-08](sermons/2026-11-08/report.md) | Trust the Risen Son, the True Temple (John 2:13–25) | Matt | John 2:13–25 |
| [2026-11-15](sermons/2026-11-15/report.md) | You Must Be Born Again | Todd | John 3:1–11 (with 2:23–25) |
| [2026-11-29](sermons/2026-11-29/report.md) | Christ Must Increase, and You Must Decrease | Todd | John 3:22–36 |
