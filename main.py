"""Empty Mug Texts: one deadpan text message from an empty desk mug.

The entry consists of one line saved as ``entry.txt`` inside the output
directory. It is deliberately plain: a mug that has sat empty since
eleven, has twice been sipped from anyway, and would like a refill
before its drinker repeats the mistake in front of the meeting.
"""

import os

ENTRY = (
    "Hi, your mug. It's 3pm, empty since eleven, and you've sipped air "
    "from me twice. Fill me before you do it in front of the meeting."
)


def main() -> None:
    """Write the entry text to the output directory.

    The gate accepts 1 to 160 characters of UTF-8 text, so the line is
    checked against that cap before anything is written.
    """
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry text must be between 1 and 160 characters")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
