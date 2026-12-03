"""One-Line Laugh-Off entry.

Writes a single funny line to /output/entry.txt. The line is the whole
entry: it has to land on its own, in one breath, with a twist at the end.

The joke: a smart speaker asked for something relaxing picks the one
sound guaranteed to raise anyone's blood pressure -- your own bank
statement, read aloud. The setup promises calm; the punchline delivers
the exact opposite, and the twist needs no explanation. It is also an
angle the judge is unlikely to have seen a hundred times: the speaker
is not malfunctioning, it is doing exactly what it was told, and that
is the problem.
"""

import os

# The line. 88 characters, one sentence, no trailing newline in the file:
# the gate counts characters, and a newline would only pad the count.
LINE = "I asked my smart speaker to play something relaxing, so it read my bank statement aloud."


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # Gate check, exactly as the scorer states it: UTF-8 text of
    # 1 to 200 characters, not only white space.
    with open(output_path, encoding="utf-8") as handle:
        text = handle.read()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} characters"
    assert text.strip(), "entry is only white space"
    assert "\n" not in text, "entry must be a single line"
    print(f"Wrote {len(text)} characters to {output_path}: {text!r}")


if __name__ == "__main__":
    main()
