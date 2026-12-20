"""One Line From a Houseplant That Has Given Up — one-line entry.

Built from 25 candidates (CANDIDATES.md): sliced rubric per judge
criterion plus a head-to-head gate. The winner names the species so
the plant voice is unmistakable, stacks three grievances the brief
names (watering, light, the new plant), states the surrender out
loud — the brief ranks a plant that has given up above one that has
only quietly given up — and ends on the accusation.
"""

import os

# Second editing pass: the line is assembled from its four beats so
# each can be checked against the criterion it carries — identity
# (clearly the plant speaking), evidence (specific grievances),
# surrender (given up, said aloud), verdict (owner accused).
IDENTITY = "I'm a succulent, not a dare"
EVIDENCE = "three dry months, one ice cube, a fern in my sunlight"
SURRENDER = "I'm done"
VERDICT = "you killed the unkillable"
CHAR_CAP = 160


def validate_entry(entry: str) -> str:
    """Gate checks: one line, 1-160 chars, every beat present in order."""
    assert 1 <= len(entry) <= CHAR_CAP, len(entry)
    assert "\n" not in entry and "\r" not in entry, "must stay one line"
    assert entry == entry.strip(), "no leading/trailing whitespace"
    assert entry.strip(), "not only white space"
    assert SURRENDER in entry, "surrender is stated, not implied"
    assert "quietly" not in entry, "brief: quietly given up loses"
    beats = [IDENTITY, EVIDENCE, SURRENDER, VERDICT]
    positions = [entry.index(beat) for beat in beats]
    assert positions == sorted(positions), "beats must stay in order"
    assert entry.endswith("."), "verdict closes the line"
    return entry


def build_entry() -> str:
    return validate_entry(f"{IDENTITY}: {EVIDENCE} — {SURRENDER}; {VERDICT}.")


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
