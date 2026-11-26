"""Write this bounty's entry: a voicemail greeting a cat would record."""

import os

ENTRY = (
    "You've reached the cat. I knocked the phone off the counter. "
    "Leave a message. I'll knock that off too."
)

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
LIMIT = 120


def main():
    text = ENTRY
    length = len(text)
    if not text.strip() or not 1 <= length <= LIMIT:
        raise SystemExit("entry length %d outside 1..%d" % (length, LIMIT))
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print("LEN=%d" % length)


if __name__ == "__main__":
    main()
