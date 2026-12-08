from pathlib import Path

PITCH = """Name: Rewind Janitor
Hook: Clean a haunted hotel where time rewinds every 30 seconds, but every mess you make stays.
Core loop: Sprint between rooms vacuuming ghosts, fixing leaks, and dodging possessed furniture before the next rewind.
Why replay: Random layouts, ghost habits, tools, and time paradoxes turn every shift into a new puzzle."""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(PITCH, encoding="utf-8")


if __name__ == "__main__":
    main()
