import os

ENTRY = (
    "Dad, I saw your name at 6:14 and let it ring because I was still "
    "mad about Sunday, call me again tonight and I swear I'll pick up "
    "on the first ring."
)

def main():
    # Gate: /output/entry.txt is UTF-8 text of 1 to 240 characters,
    # not only white space.
    assert 1 <= len(ENTRY) <= 240
    assert ENTRY.strip()
    assert len(ENTRY.encode("utf-8")) <= 160
    ENTRY.encode("ascii")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
