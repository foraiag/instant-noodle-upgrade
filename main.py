"""Write the entry text to /output/entry.txt (judge sandbox),
or to output/entry.txt beside this file when run locally.
"""

import os

ENTRY = 'Bloom the seasoning packet in a spoonful of sizzling chili crisp, then toss the hot noodles until every springy strand glistens with garlicky, tingling heat and crunchy chile.'


def main() -> None:
    assert 1 <= len(ENTRY) + 1 <= 180, f"entry plus newline must be 1-180 chars, got {len(ENTRY) + 1}"
    assert ENTRY.strip() == ENTRY, "entry must have no stray outer whitespace"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "must be one sentence"
    assert "chili crisp" in ENTRY and "noodles" in ENTRY

    if os.path.isdir("/output"):
        out_path = "/output/entry.txt"
    else:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    print(f"Wrote {len(ENTRY)} chars (+ newline) to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
