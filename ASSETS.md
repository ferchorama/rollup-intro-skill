# Assets — inventory, provenance, licences

Bundled in `assets/` (13 files incl. `models/`, ≈3.2 MB). All files are the **original bytes** as
used in the approved builds (no re-encode, no trim; md5-verified on 2026-10-30). Projects use
them by default; override with the project keys `music`, `sfx.boom|tape|sting`, `logo`,
`fonts_dir`. Measurements: ffmpeg `ebur128` integrated loudness (I), loudness range (LRA),
true peak.

## Soundtrack cues (`music/cues/`, 8 files, 10.1 MB)

Not original bytes — these are **320 kbps CBR MP3** re-encodes of the WAVs supplied in
`H:\THEROLLUPFILES\Soundtracks`, made to keep the library shippable. Chosen by name
(`--music pressure`), never by path. `manifest.json` has the measured facts, an md5 per MP3
and the md5 of each source WAV; `references/soundtracks.md` explains how to pick one.

| Key | File | Facts (measured) | Licence |
|---|---|---|---|
| `pressure` | `SIGNAL - build 01 Pressure.mp3` | 34.45 s, 320 kbps, I -15.8 LUFS, LRA 5.6 LU, peak -1.9 dBTP, 148 BPM, E major-ish | **supplied by The Rollup; not documented** |
| `bulletin` | `SIGNAL - build 02 Bulletin.mp3` | 32.95 s, I -16.7 LUFS, LRA 4.9 LU, peak -1.9 dBTP, 150 BPM, E minor | as above |
| `ascension` | `SIGNAL - build 03 Ascension.mp3` | 37.95 s, I -14.8 LUFS, LRA 4.4 LU, peak -2.0 dBTP, 152 BPM, E minor | as above |
| `pursuit` | `SIGNAL - build 06 Pursuit.mp3` | 36.45 s, I -15.2 LUFS, LRA 5.1 LU, peak -1.8 dBTP, 158 BPM, E minor | as above |
| `broadcast` | `SIGNAL - build 07 Broadcast.mp3` | 34.20 s, I -17.9 LUFS, LRA 4.8 LU, peak -2.0 dBTP, 152 BPM, A major-ish | as above |
| `dispatch` | `SIGNAL - build 08 Dispatch.mp3` | 37.70 s, I -15.8 LUFS, LRA 3.8 LU, peak -1.9 dBTP, 148 BPM, E minor | as above |
| `cue-30` | `SIGNAL - music cue 30s.mp3` | 30.00 s, I -15.0 LUFS, LRA 3.3 LU, peak -2.0 dBTP, 150 BPM, E minor | as above |
| `stem` | `SIGNAL - music stem.mp3` | 20.57 s, I -19.8 LUFS, LRA 6.9 LU, peak -4.7 dBTP, 150 BPM, C# minor-ish | as above |

Builds **04 and 05** were not in the supplied folder. Encoding is audibly transparent at
this bitrate (32-36 dB SNR vs the WAVs, identical RMS) and matters less here than in a
master, because the bed sits 10+ dB under speech.

Every cue is a **build** — restrained head, climb, hard cut at the peak — so a cue shorter
than the film must not be looped; choose a longer cue instead (the teaser's `score.py` warns
when one does not fit). The origin of these files is not documented the way the fonts' OFL
licences are: treat them as show-internal until confirmed and do not redistribute them
outside The Rollup.

| File | Role | Facts (measured) | Origin | Licence |
|---|---|---|---|---|
| `music/rollup_music_bed_32s.mp3` | music bed under the whole open, ducked ~14 dB under speech | 32.040 s, MP3 48 kHz stereo, I −12.1 LUFS, LRA 4.9 LU, peak −0.0 dBTP, 769,004 B | generated with ElevenLabs `music_v2` for an earlier Rollup build (instrumental) | **unknown / unverified** — depends on the ElevenLabs plan terms of the generating account; check before external reuse |
| `sfx/boom_deep.s16le-44100-stereo.raw` | low boom on each cut | 2.0 s, headerless s16le 44.1 kHz stereo, I −12.5 LUFS, peak 0.0 dBTP, 352,800 B | ElevenLabs `text_to_sound_effects` | **unknown / unverified** (as above) |
| `sfx/tape_stop.s16le-44100-stereo.raw` | tape-stop into the title card | 2.0 s, s16le 44.1 kHz stereo, I −13.7 LUFS, peak −1.5 dBTP, 352,800 B | ElevenLabs `text_to_sound_effects` | **unknown / unverified** |
| `sfx/sting_two_note.s16le-44100-stereo.raw` | two-note sting on the end card / logo | 3.0 s, s16le 44.1 kHz stereo, I −7.1 LUFS, LRA 20 LU, peak +0.1 dBTP, 529,200 B | ElevenLabs `text_to_sound_effects` | **unknown / unverified** |
| `logo/the_rollup_logo_white_dropshadow.png` | end-card logo | 5200×1420 RGBA PNG, 386,416 B | The Rollup brand logo (supplied by the show) | The Rollup trademark; show use only |
| `fonts/Anton-Regular.ttf` | claims, keywords | 170,812 B | Google Fonts repository | SIL OFL 1.1 (`fonts/OFL-Anton.txt`) |
| `fonts/PlayfairDisplay-Italic.ttf` | connective script phrases | 278,688 B | Google Fonts repository | SIL OFL 1.1, Reserved Font Name "Playfair Display" (`fonts/OFL-PlayfairDisplay.txt`) |
| `models/face_detection_yunet_2023mar.onnx` | face detector for `frame` and `qc --faces` (OpenCV `FaceDetectorYN`, CPU) | 232,589 B, sha256 `8f2383e4dd3cfbb4553ea8718107fc0423210dc964f9f4280604804ed2552fa4` (identical to the OpenCV Zoo file) | OpenCV Zoo, `models/face_detection_yunet` | MIT, Copyright (c) 2020 Shiqi Yu (`models/YUNET_LICENSE.txt`) |
| `fonts/BarlowCondensed-Bold.ttf` | supporting clauses | 109,912 B | Google Fonts repository | SIL OFL 1.1 (`fonts/OFL-BarlowCondensed.txt`) |

The SFX are headerless PCM (rule 012): their names state the format; introkit sniffs headers
and decodes headerless files as s16le 44.1 kHz stereo (`bytes / 176400 = seconds`).
The sting peaks at +0.1 dBTP by itself; the master limiter handles it in the mix.

## Downloaded at setup (not in the folder until `setup` / `fetch-model`)

| Model | Use | Size | Licence |
|---|---|---|---|
| `mobiuslabsgmbh/faster-whisper-large-v3-turbo` | ASR | ~1.6 GB | per its Hugging Face model card (Whisper weights are MIT) — check the card |
| `altunenes/speaker-diarization-community-1-onnx` / `embedding_model.onnx` (pinned revision) | speaker embeddings | 26.5 MB | repo declares none; it is an ONNX export of `pyannote/speaker-diarization-community-1`, which is **CC-BY-4.0** (attribution required) |

## Per-job material (not bundled)

Session recordings, transcripts and the reference render (e.g. `IMG_9231.MP4`, 33.483 s,
1920×1072) belong to The Rollup and stay with the job, not in the skill.
