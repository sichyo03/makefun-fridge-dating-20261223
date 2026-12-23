"""Your Fridge Writes Your Dating Profile — one-line entry.

The fridge sells its owner the way only an appliance that has seen
the top shelf can: earnest dating-profile claim first, then the
specific contents as evidence, then the relationship promise.
"""

import os

PROFILE = (
    "Ready to commit and already catered: 40 soy-sauce packets, one egg, "
    "and a slice of wedding cake from a wedding that wasn't his — he keeps "
    "secrets cold and leftovers longer than grudges."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, one sentence.
    assert 1 <= len(PROFILE) <= 200
    targets = {"/output", os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")}
    for out_dir in targets:
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(PROFILE)
        except OSError:
            # Local runs may not own /output; the grader sandbox does.
            if out_dir == "/output" and len(targets) > 1:
                continue
            raise


if __name__ == "__main__":
    main()
