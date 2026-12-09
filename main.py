"""make.fun entry: Funniest "I'm Not a Robot" Proof Wins.

Writes one single-sentence proof of humanity to the output file the kit
specifies (/output/entry.txt, or $MAKEFUN_OUTPUT_DIR/entry.txt).

Stdlib only. Deterministic: the same line every run.
"""

import os

ENTRY = (
    "I failed the traffic-light test twice because I waved hello at the "
    "tiny pedestrians in the photos and waited for them to wave back."
)


def validate(entry: str) -> None:
    """Guard the gate before writing: one sentence, <=25 words, 1-250 chars."""
    text = entry.strip()
    if not 1 <= len(text) <= 250:
        raise ValueError(f"entry is {len(text)} chars, must be 1-250")
    words = text.split()
    if len(words) > 25:
        raise ValueError(f"entry is {len(words)} words, must be <= 25")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
