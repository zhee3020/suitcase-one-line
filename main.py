import os

ENTRY = "You sat on me to close me, fed me fourteen outfits, wore two, then left me by the door smelling like airport and regret."


def validate(entry):
    assert 1 <= len(entry) <= 160, "entry must be 1-160 characters"
    assert entry.strip(), "entry must not be blank"
    assert "\n" not in entry, "entry must be one line"


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
