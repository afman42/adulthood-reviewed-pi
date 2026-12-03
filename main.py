"""Write one deterministic product review of adulthood."""

import os


REVIEW = (
    "No manual included: adulthood is guessing which tax box wants the number "
    "from the other tax box, then swearing it's correct."
)


def main():
    text = REVIEW
    assert 1 <= len(text.split()) <= 25
    assert "\n" not in text and "\r" not in text
    assert text[-1] in ".!?"
    assert not any(mark in text[:-1] for mark in ".!?")
    assert not any(token in text.lower() for token in ("http", "www.", "@", "#"))

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as output:
        output.write(text)


if __name__ == "__main__":
    main()
