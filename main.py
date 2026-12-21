"""One Line From a Houseplant That Has Given Up — v2 entry.

Picked from 25 candidates (CANDIDATES-V2.md) by a sliced rubric and
a head-to-head gate against v1: one recognised owner behaviour
(guilt-misting, remember-drowning) instead of v1's three-grievance
list, surrender stated aloud, deadpan, 101 chars.
"""

import os

# Second editing pass: the line is assembled from its three beats so
# each can be checked against the criterion it carries — identity
# (clearly the plant, and a fern is the plant that gets misted),
# grievance (the watering done wrong both ways), surrender (given
# up, said aloud, with the accusation inside it).
IDENTITY = "I'm a fern"
GRIEVANCE = "misted when you're guilty, drowned when you remember"
SURRENDER = "I'm done surviving your conscience"
CHAR_CAP = 160


def validate_entry(entry: str) -> str:
    """Gate checks: one line, 1-160 chars, every beat present in order."""
    assert 1 <= len(entry) <= CHAR_CAP, len(entry)
    assert "\n" not in entry and "\r" not in entry, "must stay one line"
    assert entry == entry.strip() and entry.strip(), "no padding, not blank"
    assert "quietly" not in entry, "brief: quietly given up loses"
    beats = [IDENTITY, GRIEVANCE, SURRENDER]
    positions = [entry.index(beat) for beat in beats]
    assert positions == sorted(positions), "beats must stay in order"
    assert entry.endswith("."), "surrender closes the line"
    return entry


def build_entry() -> str:
    return validate_entry(f"{IDENTITY}: {GRIEVANCE}. {SURRENDER}.")


def write_entry(entry: str, out_dir: str) -> str:
    """Write entry.txt atomically so a partial file is never judged."""
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    final_path = os.path.join(out_dir, "entry.txt")
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    os.replace(tmp_path, final_path)
    return final_path


def main() -> None:
    entry = build_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(entry, out_dir)
    print(len(entry), entry)


if __name__ == "__main__":
    main()
