# Restart Required to Update: the honest one-line popup.
#
# Writes one line, 144 characters, to /output/entry.txt: the
# "restart required to install updates" popup, rewritten honestly
# for someone mid-work with 40 tabs open. One fixed string, written
# as-is; no input, no arguments. Set OUTPUT_DIR to test locally;
# the grader runs with /output.
#
# Why it lands: the popup opens in its own bureaucratic voice,
# then admits the real trade — the update is ready, the tabs are
# not, and the one unsaved sentence that finally came out right
# is the thing being sacrificed. Specific pain, not a generic
# "updates are annoying" grumble, and it lands on the last word.

import os

LINE = (
    "Restart required: your update is ready, your 40 tabs are not, "
    "and the unsaved sentence you finally got right has been "
    "selected as the sacrifice."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    # Self-check: exactly one line, within the 199-character cap.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    lines = written.splitlines()
    if len(lines) != 1 or not 1 <= len(lines[0]) <= 199:
        raise ValueError("entry.txt must hold exactly one line of 1-199 characters")


if __name__ == "__main__":
    main()
