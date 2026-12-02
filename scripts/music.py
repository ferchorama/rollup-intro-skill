#!/usr/bin/env python3
"""music -- choose the soundtrack for a cold open.

The skill ships eight SIGNAL cues in `assets/music/cues/`. They are all 148-158 BPM
news-builds, so the choice is editorial (which one fits the story), not technical. This
tool is the one place that knows where they are and what they measure, so every step that
needs a bed resolves the name the same way.

    python scripts/music.py --list                 # what is available, with measured facts
    python scripts/music.py --pick pressure        # print the absolute path (for shell use)
    python scripts/music.py --set pressure --project P.json     # write "music" into a project
    python scripts/music.py --set default --project P.json      # back to the bundled MP3 bed

A cue may be named by its key (`pressure`), its full file name, or a path to any audio file
of your own. The kit's own `--music` flag and `assemble --music` call into this resolver, so
`pressure`, `PRESSURE`, `SIgNal - build 01 Pressure.wav` and
`assets/music/cues/SIGNAL - build 01 Pressure.wav` all mean the same cue.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
CUES = SKILL / "assets" / "music" / "cues"
MANIFEST = CUES / "manifest.json"

# The bed the skill shipped before the cue library existed. Kept as the default so an
# existing project renders exactly as it did; `--set` any key to move off it.
DEFAULT_BED = SKILL / "assets" / "music" / "rollup_music_bed_32s.mp3"


def load_manifest() -> list[dict]:
    if not MANIFEST.is_file():
        return []
    return json.loads(MANIFEST.read_text(encoding="utf-8")).get("cues", [])


def _norm(s: str) -> str:
    """Fold a name to letters+digits so 'build 01 Pressure' == 'Pressure' == 'pressure'."""
    return "".join(ch for ch in s.lower() if ch.isalnum())


def resolve(name: str | None) -> Path:
    """Name -> path. Raises SystemExit with the available keys when nothing matches."""
    if not name or name.lower() in ("default", "bundled", "bed"):
        return DEFAULT_BED

    cues = load_manifest()

    # 1. exact key
    for c in cues:
        if c["key"] == name.lower():
            return CUES / c["file"]

    # 2. a file that exists as given (relative to cwd, then to the skill)
    for cand in (Path(name).expanduser(), SKILL / name):
        if cand.is_file():
            return cand.resolve()

    # 3. fuzzy: 'pressure', 'build 01', 'SIGNAL - build 01 Pressure.wav', 'cue 30'
    want = _norm(name)
    scored = []
    for c in cues:
        hay = (_norm(c["key"]), _norm(c["file"]), _norm(c["label"]))
        for h in hay:
            if h and (want == h or want in h or h in want):
                scored.append((abs(len(h) - len(want)), c))
                break
    if scored:
        scored.sort(key=lambda t: t[0])
        best = scored[0][1]
        if len(scored) > 1 and scored[0][0] == scored[1][0]:
            print(f"music: '{name}' is ambiguous between "
                  f"{scored[0][1]['key']} and {scored[1][1]['key']}; pick one by key",
                  file=sys.stderr)
            raise SystemExit(2)
        print(f"music: '{name}' -> {best['key']}", file=sys.stderr)
        return CUES / best["file"]

    keys = ", ".join(c["key"] for c in cues) or "(no manifest)"
    raise SystemExit(f"music: no cue matches '{name}'. Available: {keys}\n"
                     f"       (or pass a path to an audio file)")


def describe() -> str:
    cues = load_manifest()
    if not cues:
        return f"no cue manifest at {MANIFEST} -- the skill still has the bundled bed: {DEFAULT_BED.name}"
    rows = [("KEY", "LEN", "BPM", "KEY SIG", "LRA", "ENERGY", "FILE")]
    for c in cues:
        rows.append((
            c["key"],
            f"{c['seconds']:.1f}s",
            f"{c['bpm']:.0f}" if c.get("bpm") else "?",
            c.get("key_sig") or "?",
            f"{c['lra_lu']:.1f} LU" if c.get("lra_lu") is not None else "?",
            c.get("shape", ""),
            c["label"],
        ))
    widths = [max(len(r[i]) for r in rows) for i in range(len(rows[0]))]
    out = ["Soundtracks (all news-builds; pick by how urgent the story is, not by tempo)"]
    for k, r in enumerate(rows):
        out.append("  " + "  ".join(v.ljust(w) for v, w in zip(r, widths)).rstrip())
        if k == 0:
            out.append("  " + "  ".join("-" * w for w in widths))
    out.append("")
    out.append(f"  default  {DEFAULT_BED.name}  (the pre-cue-library bed, still what an "
               f"untouched project uses)")
    return "\n".join(out)


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description="choose the cold-open soundtrack")
    ap.add_argument("--list", action="store_true", help="show the available cues and their measurements")
    ap.add_argument("--pick", metavar="NAME", help="print the absolute path of a cue")
    ap.add_argument("--set", metavar="NAME", help="set the project's music to a cue")
    ap.add_argument("--project", help="project json to edit with --set")
    ap.add_argument("--relative", action="store_true",
                    help="with --pick, print a path relative to the skill folder")
    a = ap.parse_args(argv)

    if a.list or not any((a.pick, a.set)):
        print(describe())
        if not a.list:
            print("\n  --pick <key>                    print its path\n"
                  "  --set <key> --project P.json    use it for that project")
        return

    if a.pick:
        p = resolve(a.pick)
        if a.relative:
            try:
                p = p.relative_to(SKILL)
            except ValueError:
                pass
        print(p.as_posix())
        return

    if a.set:
        if not a.project:
            raise SystemExit("music: --set needs --project <project.json>")
        p = resolve(a.set)
        pp = Path(a.project).expanduser()
        if not pp.is_file():
            raise SystemExit(f"music: no project at {pp}")
        proj = json.loads(pp.read_text(encoding="utf-8"))
        old = proj.get("music")
        # Absolute, because build resolves a relative `music` against the *project's*
        # folder, not the skill's.
        proj["music"] = str(p)
        pp.write_text(json.dumps(proj, indent=2) + "\n", encoding="utf-8")
        print(f"music: {pp.name}  {Path(old).name if old else 'default'} -> {p.name}")
        return


if __name__ == "__main__":
    main()
