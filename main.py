"""make.fun entry for 'The 3 A.M. Outage Status Page: One Calm Line'."""

from pathlib import Path

ENTRY = (
    "3:14 AM outage: production down since 2:41. "
    "I watched the graph hoping it was lying; it wasn't. "
    "Payments safe, rolling back, update 3:30."
)


def main() -> None:
    payload = ENTRY.encode("utf-8")
    assert len(ENTRY.encode("utf-8")) == 137, f"Expected 137 bytes, got {len(payload)}"
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
