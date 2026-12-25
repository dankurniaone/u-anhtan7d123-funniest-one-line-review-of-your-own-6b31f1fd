import os

LINE = (
    "Mum, my 2026 in review: you left your fern with me in January, "
    "I called it 'thriving' every Sunday, and by December I was "
    "watering the third one, which was plastic."
)


def write_entry():
    if not 1 <= len(LINE) <= 200:
        raise SystemExit("line is outside the 1 to 200 character gate")

    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    for fallback in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        if fallback not in targets:
            targets.append(fallback)

    written = False
    for path in targets:
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            written = True
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    write_entry()
