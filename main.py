"""What your phone battery really thinks of you.

Design notes: a deadpan witness at 3% - one specific all-day moment
(typing a laugh with a tax auditor's face) so the last beat lands as
the punchline. One line, one sentence, no extra framing.
"""

import os

ENTRY = "At 3%, I have watched you type 'haha' all day with the face of a tax auditor."


def output_dir():
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.isabs(raw):
        return raw
    base = os.environ.get("MAKEFUN_BOT_DIR") or os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base, raw)


def self_check(text):
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be whitespace"
    assert len(text.split()) <= 25, "entry must be at most 25 words"
    assert chr(10) not in text and chr(13) not in text, "entry must be one line"
    assert text.split()[0] == "At", "entry opens at the battery level"
    assert "  " not in text, "single spaces only"
    assert text.endswith("."), "entry must end as one sentence"
    body = text[:-1]
    assert "." not in body and "!" not in body and "?" not in body, "one sentence only"


def main():
    self_check(ENTRY)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(path)
    print(len(ENTRY.encode("utf-8")))


if __name__ == "__main__":
    main()
