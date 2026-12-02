# Soundtracks

Eight cues are bundled in `assets/music/cues/`. They are all **news-builds**: they start
restrained, climb, and end on a hard cut at their peak, between 148 and 158 BPM. That
sameness is deliberate — it means the choice is editorial (which one carries *this* story),
not technical. Nothing here was judged by ear: every number is measured, and
`assets/music/cues/manifest.json` holds the same data in machine-readable form.

## What ships

| key | file | len | BPM | key | LRA | energy |
|---|---|---|---|---|---|---|
| `pressure` | build 01 Pressure | 34.5 s | 148 | E major | 5.6 LU | builds to a late peak |
| `bulletin` | build 02 Bulletin | 33.0 s | 150 | E minor | 4.9 LU | builds to a late peak |
| `ascension` | build 03 Ascension | 38.0 s | 152 | E minor | 4.4 LU | builds to a late peak |
| `pursuit` | build 06 Pursuit | 36.5 s | 158 | E minor | 5.1 LU | builds to a late peak |
| `broadcast` | build 07 Broadcast | 34.2 s | 152 | A major | 4.8 LU | builds to a late peak |
| `dispatch` | build 08 Dispatch | 37.7 s | 148 | E minor | 3.8 LU | builds to a late peak |
| `cue-30` | music cue 30s | 30.0 s | 150 | E minor | 3.3 LU | builds to a late peak |
| `stem` | music stem | 20.6 s | 150 | C# minor | 6.9 LU | builds to a late peak |

Builds **04 and 05** were not in the supplied folder.

Notes on reading the table:

* **LRA** is loudness range: how much the cue travels. `stem` (6.9 LU) and `pressure`
  (5.6 LU) move the most; `cue-30` (3.3 LU) and `dispatch` (3.8 LU) are the flattest and
  safest under dense speech.
* **Key** is a chroma estimate with confidence 0.48–0.74, so treat it as "broadly E minor",
  not as a transposition reference. Two cues are major-ish (`pressure`, `broadcast`).
* **`frames_per_beat_30fps`** in the manifest lets you cut picture to the grid
  (≈12.2 frames at 148 BPM, ≈11.4 at 158) when a drop should land on a cut.
* Every cue except `stem`, `cue-30` and `dispatch` is longer than a 32 s cold open, so the
  tail is simply not used. That is the normal case and needs no handling.

## Choosing one

The kit lists them and resolves any name you can remember:

```bash
python scripts/music.py --list                 # the table above
python scripts/music.py --pick pressure        # the absolute path
```

For a render, either set the choice once or override it per run:

```bash
# once, on the project — survives later builds
python scripts/music.py --set pursuit --project intros/work/project_A.framed.json
python scripts/introkit.py assemble --sets sets.json --set A --music pursuit   # same thing

# per run, without touching the project
python scripts/introkit.py build --project P.framed.json --words W.json --music dispatch
python scripts/remokit.py build --project P.framed.json --words W.json --music dispatch
```

`--music` accepts a key, the cue's file name, or a path to any audio file of your own:

```
pressure
SIGNAL - build 01 Pressure.mp3
H:/my/music/custom_bed.mp3
```

`default` (or omitting the flag) keeps `assets/music/rollup_music_bed_32s.mp3`, the bed the
skill shipped before this library existed — an untouched project renders exactly as before.

### Which one to pick

The measured facts say the differences are small, so pick on story, then check the facts:

| the story is… | start with |
|---|---|
| escalating, a consequence is coming | `pressure` (largest LRA, major) |
| a straight news bulletin, dense voiceover | `bulletin`, `cue-30` (flat, leaves room) |
| a long reveal with a late payoff | `ascension` (longest at 38 s) |
| urgent, fast, chase | `pursuit` (158 BPM, the fastest) |
| institutional, official, wide | `broadcast` (A major) |
| a hard-news dispatch, little room for music | `dispatch` (3.8 LU) |

Then confirm it on the film, never on the table: `introkit build --audio-only` prints the bed
level, the auto-duck and the speech/music gap per shot.

## How they are used

Level and ducking do not change per cue — the kit normalises whatever bed it is given to
`music_rms_db` (default **−26 dB RMS**) and auto-duck 180 ms cosine ramps so speech sits
~10.6 dB over the bed. A cue arriving at −15 LUFS and one at −20 LUFS therefore mix to the
same place; only the arrangement differs.

## Encoding

The cues ship as **320 kbps CBR MP3, 48 kHz stereo** (10.1 MB for all eight, down from
48.4 MB as WAV). They were decoded from the supplied WAVs with
`libmp3lame -b:a 320k -map_metadata -1`; each WAV's md5 is kept in the manifest as
`source_wav_md5`, so the encode stays auditable.

Checked against the WAVs before the swap: **32–36 dB SNR**, identical RMS, and peak drift
within ±0.2 dB. At this bitrate MP3 is transparent for a music bed that sits 10+ dB under
speech, so the encode cannot be heard in the mix — and the mix level, duck and fade are
unchanged because the kit normalises the bed it is given.

## Provenance

Supplied by The Rollup in `H:\THEROLLUPFILES\Soundtracks`, then encoded to MP3 at 320 kbps
(never resampled, never trimmed, never level-changed; md5 of every source WAV is in the
manifest). The origin and licence of these files is **not documented** in the folder —
unlike `assets/fonts`, which ship their OFL licences. Treat them as show-internal until that
is confirmed, and do not redistribute them outside the show.
