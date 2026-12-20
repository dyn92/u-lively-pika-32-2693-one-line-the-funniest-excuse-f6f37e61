import os

# Store-listing voice first: what the app does, the benefit in sentence one,
# concrete features, then a download close. The embedded excuse itself is
# well under 160 characters; the whole description stays under the
# 500-character gate. Draft excuse was about traffic; the alarm-clock
# divorce is fresher, more specific, and gives the app a memorable sample.
ENTRY = (
    "SorryNotSorry turns being late into a boss-ready excuse in one tap. "
    "Pick how late you are, choose believable or gloriously unhinged, and "
    "copy lines like: 'My alarm clock filed for divorce and took the "
    "snooze button in the settlement.' Save favorites, rate how "
    "believable each line sounds, and download now to arrive late like "
    "you meant it."
)


def main():
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 500 and ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
