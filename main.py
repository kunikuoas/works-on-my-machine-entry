"""Write the one-line excuse to /output/entry.txt."""

import os

MAX_CHARS = 280  # the gate: 1 to 280 characters, not only white space
LINE = (
    "Because the full sentence was 'works on my machine, after I installed "
    "the missing dependencies by hand, set three secret env vars, and "
    "restarted it twice whispering please' — and I ran out of courage."
)


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
