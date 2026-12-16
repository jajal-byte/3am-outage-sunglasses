from pathlib import Path

ENTRY = "3:14 AM outage: production down since 2:41. I watched the graph hoping it was lying; it wasn't. Payments safe, rolling back, update 3:30."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
