#!/usr/bin/env python3
"""Best AI Shorts Formula — writes one compact formula (<=280 chars) to /output/entry.txt.

Python 3.13, standard library only, deterministic, no network.
"""

from pathlib import Path

ENTRY = (
    "AI<60s|HOOK0-2s:06:00alarm,$blur;"
    "'I slept,AI farmed-did it profit?';openloop:$hid|"
    "CAP:word-by-word Anton-Bold,low-mid;"
    "yellow $/times/FAIL=loopclues|"
    "MAP:0-4alarm,02:00@4-9,03:30@9-14,05:00@14-19,"
    "FAIL19-24=REHOOK,reveal$24-30>loop+nextQ|"
    "TOOL:Runway9:16,11Labs1.05x,CapCut,cut>0.2s"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry must be 1-280 characters, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
