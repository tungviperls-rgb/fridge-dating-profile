"""Your Fridge Writes Your Dating Profile — make.fun entry.

Writes the fridge's one-line dating profile for its owner to
/output/entry.txt, falling back to ./entry.txt when /output is
not writable (local runs).
"""

import os

ENTRY = (
    "Seeking commitment: he stocks me with five chicken lunches "
    "every Sunday, then ghosts four by Wednesday."
)


def candidate_paths():
    override = os.environ.get("ENTRY_OUTPUT")
    if override:
        yield override
        return
    yield "/output/entry.txt"
    yield os.path.join(os.getcwd(), "entry.txt")


def main():
    last_error = None
    for path in candidate_paths():
        try:
            parent = os.path.dirname(os.path.abspath(path))
            os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY)
            return
        except OSError as exc:  # /output unavailable on a local run
            last_error = exc
    raise last_error


if __name__ == "__main__":
    main()
