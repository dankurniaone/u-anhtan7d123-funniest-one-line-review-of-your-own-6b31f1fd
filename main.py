import os

LINE = (
    "Mum left her fern with me in January; I killed two, bought a plastic "
    "third, and every Sunday she video-calls it to say it's thriving."
)


def output_dirs():
    candidates = [
        os.environ.get("MAKEFUN_OUTPUT_DIR"),
        "/output",
        os.path.join(os.getcwd(), "output"),
    ]
    dirs = []
    for candidate in candidates:
        if candidate and candidate not in dirs:
            dirs.append(candidate)
    return dirs


def main():
    for directory in output_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    main()
