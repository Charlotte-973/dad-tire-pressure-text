"""Text From Dad entry: writes one dad text reply to /output/entry.txt."""

import os

LINE = "Put air in your tires while you were inside. You're welcome. One was at 19. Nineteen."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Local fallback only if /output is not writable; primary path above.
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
