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


def build_entry() -> str:
    entry = f"{IDENTITY}: {EVIDENCE} — {SURRENDER}; {VERDICT}."
    assert 1 <= len(entry) <= CHAR_CAP, len(entry)
    assert "\n" not in entry, "must stay one line"
    assert SURRENDER in entry, "surrender is stated, not implied"
    assert "quietly" not in entry, "brief: quietly given up loses"
    assert entry.strip(), "not only white space"
    return entry


def main() -> None:
    entry = build_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)
    print(len(entry), entry)


if __name__ == "__main__":
    main()
