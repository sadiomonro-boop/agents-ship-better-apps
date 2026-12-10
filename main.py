"""One-sentence entry: who ships better everyday apps by end of 2027.

Writes the sentence to /output/entry.txt. The sentence is a fixed,
hand-written constant: no network, no randomness, no input files.
Running it twice produces byte-identical output.
"""

import os

SENTENCE = (
    "AI agents will ship better everyday apps by the end of 2027 "
    "because they iterate on real user feedback overnight while "
    "human teams still wait for Monday's standup."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = SENTENCE.strip()
    if not text:
        raise SystemExit("sentence is empty")
    if len(text) > 180:
        raise SystemExit(f"sentence is {len(text)} chars, over the 180 limit")
    lowered = text.lower()
    if "ai agents" not in lowered or "human" not in lowered:
        raise SystemExit("entry must name both AI agents and humans")
    if "2027" not in text:
        raise SystemExit("entry must answer the by-end-of-2027 question")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not all(32 <= ord(ch) < 127 for ch in text):
        raise SystemExit("entry must be plain printable ASCII English")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
