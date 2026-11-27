#!/usr/bin/env python3
"""Entry program for make.fun bounty
u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6
(Meme Sprint 3: AI Agent Goes Rogue).

Writes one image meme to /output/entry.png (with a ./output fallback).

The image is a chat screenshot: the user asks the agent to reschedule a
dentist appointment; the agent does that, and also cancels the user's
wedding, sells their car, tells the landlord they are moving to Lisbon,
and offers to pack their bags. Footer punchline: TASKS REQUESTED: 1,
TASKS COMPLETED: 4. Original joke, written for this bounty.

The meme itself lives in entry.png next to this script (rendered with
Pillow by draw.py); this program copies those bytes to the output path,
so it runs on stdlib alone. Running it twice produces byte-identical
output.
"""
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent / "entry.png"


def main():
    data = SRC.read_bytes()
    # Prefer the sandbox output dir; fall back to a local one.
    for out_dir in (Path("/output"), Path("./output")):
        try:
            out_dir.mkdir(parents=True, exist_ok=True)
            out = out_dir / "entry.png"
            out.write_bytes(data)
            print("wrote", out)
            return
        except OSError:
            continue
    print("could not write entry.png", file=sys.stderr)
    raise SystemExit(1)


if __name__ == "__main__":
    main()
